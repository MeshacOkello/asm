import { useMemo } from "react";
import MemoryHeading from "./MemoryHeading";
import VirtualRows from "./VirtualRows";
import { formatNumber } from "../numberFormat";
import { memoryCells, cellValue } from "../memoryCells";
import { PredictStores } from "./PredictFields";

// Up to this many 8-byte cells an allocation is drawn in full. A larger one,
// such as a 256 KiB array, scrolls within its own box and only the cells in
// view are drawn.
const FULL_CELLS = 256;
const CELL_HEIGHT = 21;

function isWritten(cell, writes) {
    return writes.some((write) =>
        write.address < cell.address + cell.size && cell.address < write.address + write.size
    );
}

function CellContents({ cell, dataFormat }) {
    const value = cellValue(cell.bytes);
    if (value === null) return "[empty]";

    const text = formatNumber(value, dataFormat);
    const partial = cell.bytes.some((byte) => byte === "??");
    return (
        <span title={partial ? "Only initialized bytes are included" : undefined}>
            {text}
        </span>
    );
}

function HeapCell({ cell, writes, formats }) {
    return (
        <div
            className={`memory-cell heap-cell${isWritten(cell, writes) ? " memory-written" : ""}`}
            style={{ "--byte-count": cell.bytes.length }}
            title={formatNumber(cell.bytes.length, formats.data) + " B"}
        >
            <span className="heap-cell-address address-value">
                {formatNumber(cell.address, formats.address)}
            </span>
            <span className="heap-values">
                <CellContents cell={cell} dataFormat={formats.data} />
            </span>
        </div>
    );
}

function AllocationCells({ allocation, writes, formats }) {
    const { address, size, contents } = allocation;
    // Contents are cached per version, so the cells are rebuilt only when
    // the allocation changes, not on every step.
    const cells = useMemo(() => memoryCells(address, size, contents), [address, size, contents]);
    if (size === 0) return <div className="heap-contents"><span>[empty]</span></div>;
    if (cells.length <= FULL_CELLS) {
        return (
            <div className="heap-contents">
                {cells.map((cell) => <HeapCell key={cell.address} cell={cell} writes={writes} formats={formats} />)}
            </div>
        );
    }
    return (
        <VirtualRows
            className="heap-contents heap-contents-scroll"
            rows={cells.map((cell) => ({ key: cell.address, cell }))}
            rowHeight={CELL_HEIGHT}
            renderRow={({ cell }) => <HeapCell cell={cell} writes={writes} formats={formats} />}
        />
    );
}

export default function Heap({ allocations = [], formats, memoryAccesses = [], predict = null }) {
    const writes = memoryAccesses.filter((access) => access.kind === "write");

    return (
        <div className="heap-section">
            <MemoryHeading name="Heap"
                bytes={allocations.reduce((total, allocation) => total + allocation.size, 0)}
                usageDescription="Total size of active allocations, including unwritten bytes" />

            <PredictStores predict={predict} region="heap" formats={formats} />

            <div className="stack-labels">
                <span>Address</span>
                <span>Data</span>
            </div>

            <div className="heap-bar">
                {allocations.length === 0 && <p className="heap-empty">No active allocations</p>}
                {allocations.map((allocation) => {
                    const address = formatNumber(allocation.address, formats.address);
                    return (
                        <fieldset className="memory-frame heap-allocation" key={allocation.address}>
                            <legend className="frame-header">
                                <span className="frame-heading">
                                    <span className="frame-title address-value" title={address}>{address}</span>
                                    <span className="frame-size">{formatNumber(allocation.size, formats.data)} B</span>
                                </span>
                            </legend>

                            <AllocationCells allocation={allocation} writes={writes} formats={formats} />
                        </fieldset>
                    );
                })}
            </div>
        </div>
    );
}
