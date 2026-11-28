// Generated from fib.c by build_harness.py. Do not edit.
// clang --target=aarch64-linux-gnu -O1 -S -mgeneral-regs-only -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-stack-protector -fno-pic -fno-pie -fno-addrsig -fno-ident -ffreestanding -fno-builtin
	.text
	.globl	rand                            // -- Begin function rand
	.p2align	2
	.type	rand,@function
rand:                                   // @rand
// %bb.0:
	adrp	x11, iRandSeeded
	adrp	x8, iRandRear
	adrp	x10, auRandState
	add	x10, x10, :lo12:auRandState
	ldrb	w12, [x11, :lo12:iRandSeeded]
	adrp	x9, iRandFront
	tbnz	w12, #0, .LBB0_6
// %bb.1:
	mov	x13, #64377                     // =0xfb79
	adrp	x16, auRandState
	mov	w14, #1                         // =0x1
	movk	x13, #8163, lsl #16
	mov	w15, #62237                     // =0xf31d
	mov	w12, #4                         // =0x4
	movk	x13, #1455, lsl #32
	movk	w15, #1, lsl #16
	str	w14, [x16, :lo12:auRandState]
	movk	x13, #16807, lsl #48
	mov	w16, #16807                     // =0x41a7
	mov	x17, #-2836                     // =0xfffffffffffff4ec
	mov	w18, #2147483647                // =0x7fffffff
.LBB0_2:                                // =>This Inner Loop Header: Depth=1
	smulh	x0, x14, x13
	asr	x1, x0, #15
	add	x0, x1, x0, lsr #63
	msub	x14, x0, x15, x14
	mul	x14, x14, x16
	madd	x14, x0, x17, x14
	add	x0, x14, x18
	cmp	x14, #0
	csel	x14, x0, x14, lt
	str	w14, [x10, x12]
	add	x12, x12, #4
	cmp	x12, #124
	b.ne	.LBB0_2
// %bb.3:
	mov	w12, wzr
	mov	w13, #3                         // =0x3
	mov	w14, #310                       // =0x136
	str	w13, [x9, :lo12:iRandFront]
	str	wzr, [x8, :lo12:iRandRear]
.LBB0_4:                                // =>This Inner Loop Header: Depth=1
	ldr	w15, [x10, w12, sxtw #2]
	ldr	w16, [x10, w13, sxtw #2]
	add	w17, w13, #1
	add	w18, w12, #1
	cmp	w17, #31
	add	w15, w16, w15
	str	w15, [x10, w13, sxtw #2]
	csinc	w13, wzr, w13, eq
	cmp	w18, #31
	csinc	w12, wzr, w12, eq
	subs	w14, w14, #1
	b.ne	.LBB0_4
// %bb.5:
	str	w12, [x8, :lo12:iRandRear]
	mov	w12, #1                         // =0x1
	str	w13, [x9, :lo12:iRandFront]
	strb	w12, [x11, :lo12:iRandSeeded]
.LBB0_6:
	ldrsw	x11, [x8, :lo12:iRandRear]
	ldrsw	x12, [x9, :lo12:iRandFront]
	ldr	w13, [x10, x11, lsl #2]
	ldr	w14, [x10, x12, lsl #2]
	add	w13, w14, w13
	add	w14, w12, #1
	str	w13, [x10, x12, lsl #2]
	cmp	w14, #31
	add	w14, w11, #1
	lsr	w0, w13, #1
	csinc	w10, wzr, w12, eq
	cmp	w14, #31
	str	w10, [x9, :lo12:iRandFront]
	csinc	w9, wzr, w11, eq
	str	w9, [x8, :lo12:iRandRear]
	ret
.Lfunc_end0:
	.size	rand, .Lfunc_end0-rand
                                        // -- End function
	.globl	BigInt_new                      // -- Begin function BigInt_new
	.p2align	2
	.type	BigInt_new,@function
BigInt_new:                             // @BigInt_new
// %bb.0:
	stp	x29, x30, [sp, #-32]!           // 16-byte Folded Spill
	mov	w1, #8                          // =0x8
	str	x19, [sp, #16]                  // 8-byte Folded Spill
	mov	x19, x0
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	mov	x29, sp
	bl	calloc
	cbz	x0, .LBB1_3
// %bb.1:
	cbz	x19, .LBB1_3
// %bb.2:
	mov	w8, #1                          // =0x1
	stp	x8, x19, [x0]
.LBB1_3:
	ldr	x19, [sp, #16]                  // 8-byte Folded Reload
	ldp	x29, x30, [sp], #32             // 16-byte Folded Reload
	ret
.Lfunc_end1:
	.size	BigInt_new, .Lfunc_end1-BigInt_new
                                        // -- End function
	.globl	BigInt_free                     // -- Begin function BigInt_free
	.p2align	2
	.type	BigInt_free,@function
BigInt_free:                            // @BigInt_free
// %bb.0:
	b	free
.Lfunc_end2:
	.size	BigInt_free, .Lfunc_end2-BigInt_free
                                        // -- End function
	.globl	BigInt_assignFromHexStr         // -- Begin function BigInt_assignFromHexStr
	.p2align	2
	.type	BigInt_assignFromHexStr,@function
BigInt_assignFromHexStr:                // @BigInt_assignFromHexStr
// %bb.0:
	ldrb	w9, [x1]
	cbz	w9, .LBB3_5
// %bb.1:
	mov	w8, #1                          // =0x1
	mov	w10, #223                       // =0xdf
	b	.LBB3_3
.LBB3_2:                                //   in Loop: Header=BB3_3 Depth=1
	ldrb	w9, [x1, x8]
	add	x8, x8, #1
	cbz	w9, .LBB3_6
.LBB3_3:                                // =>This Inner Loop Header: Depth=1
	sub	w11, w9, #58
	cmn	w11, #11
	b.hi	.LBB3_2
// %bb.4:                               //   in Loop: Header=BB3_3 Depth=1
	and	w9, w9, w10
	sub	w9, w9, #71
	cmn	w9, #6
	b.hs	.LBB3_2
.LBB3_5:
	mov	w0, wzr
	ret
.LBB3_6:
	stp	x29, x30, [sp, #-48]!           // 16-byte Folded Spill
	stp	x20, x19, [sp, #32]             // 16-byte Folded Spill
	mov	x19, x0
	mov	x20, x0
	str	x21, [sp, #16]                  // 8-byte Folded Spill
	mov	x21, x1
	mov	w1, wzr
	str	xzr, [x19], #8
	mov	x0, x19
	mov	w2, #262144                     // =0x40000
	mov	x29, sp
	bl	memset
	ldrb	w11, [x21]
	cbz	w11, .LBB3_19
// %bb.7:
	ldr	x10, [x20]
	mov	x8, x21
	mov	x9, x20
	b	.LBB3_9
.LBB3_8:                                //   in Loop: Header=BB3_9 Depth=1
	ldrb	w11, [x8, #1]!
	cbz	w11, .LBB3_19
.LBB3_9:                                // =>This Loop Header: Depth=1
                                        //     Child Loop BB3_16 Depth 2
	sub	w12, w11, #48
	cmp	w12, #9
	b.hi	.LBB3_11
// %bb.10:                              //   in Loop: Header=BB3_9 Depth=1
	mov	w11, w11
	sub	x11, x11, #48
	cmp	x10, #1
	b.ge	.LBB3_15
	b	.LBB3_13
.LBB3_11:                               //   in Loop: Header=BB3_9 Depth=1
	sub	w12, w11, #97
	mov	w11, w11
	cmp	w12, #5
	b.hi	.LBB3_14
// %bb.12:                              //   in Loop: Header=BB3_9 Depth=1
	sub	x11, x11, #87
	cmp	x10, #1
	b.ge	.LBB3_15
.LBB3_13:                               //   in Loop: Header=BB3_9 Depth=1
	mov	x12, xzr
	cbnz	x11, .LBB3_18
	b	.LBB3_8
.LBB3_14:                               //   in Loop: Header=BB3_9 Depth=1
	sub	x11, x11, #55
	cmp	x10, #1
	b.lt	.LBB3_13
.LBB3_15:                               //   in Loop: Header=BB3_9 Depth=1
	mov	x12, x19
	mov	x13, x10
.LBB3_16:                               //   Parent Loop BB3_9 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x14, [x12]
	subs	x13, x13, #1
	orr	x15, x11, x14, lsl #4
	lsr	x11, x14, #60
	str	x15, [x12], #8
	b.ne	.LBB3_16
// %bb.17:                              //   in Loop: Header=BB3_9 Depth=1
	mov	x12, x10
	cbz	x11, .LBB3_8
.LBB3_18:                               //   in Loop: Header=BB3_9 Depth=1
	add	x10, x10, #1
	str	x11, [x19, x12, lsl #3]
	str	x10, [x9]
	b	.LBB3_8
.LBB3_19:
	ldp	x20, x19, [sp, #32]             // 16-byte Folded Reload
	mov	w0, #1                          // =0x1
	ldr	x21, [sp, #16]                  // 8-byte Folded Reload
	ldp	x29, x30, [sp], #48             // 16-byte Folded Reload
	ret
.Lfunc_end3:
	.size	BigInt_assignFromHexStr, .Lfunc_end3-BigInt_assignFromHexStr
                                        // -- End function
	.globl	BigInt_largest                  // -- Begin function BigInt_largest
	.p2align	2
	.type	BigInt_largest,@function
BigInt_largest:                         // @BigInt_largest
// %bb.0:
	mov	w10, #8                         // =0x8
	mov	w8, #8                          // =0x8
	mov	x9, #-1                         // =0xffffffffffffffff
	movk	w10, #4, lsl #16
.LBB4_1:                                // =>This Inner Loop Header: Depth=1
	str	x9, [x0, x8]
	add	x8, x8, #8
	cmp	x8, x10
	b.ne	.LBB4_1
// %bb.2:
	mov	w8, #32768                      // =0x8000
	str	x8, [x0]
	ret
.Lfunc_end4:
	.size	BigInt_largest, .Lfunc_end4-BigInt_largest
                                        // -- End function
	.globl	BigInt_random                   // -- Begin function BigInt_random
	.p2align	2
	.type	BigInt_random,@function
BigInt_random:                          // @BigInt_random
// %bb.0:
	stp	x29, x30, [sp, #-64]!           // 16-byte Folded Spill
	stp	x20, x19, [sp, #48]             // 16-byte Folded Spill
	mov	x20, x0
	mov	x19, x0
	str	xzr, [x20], #8
	mov	x0, x20
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	stp	x24, x23, [sp, #16]             // 16-byte Folded Spill
	stp	x22, x21, [sp, #32]             // 16-byte Folded Spill
	mov	x29, sp
	bl	memset
	bl	rand
	ands	w21, w0, #0x7fff
	b.eq	.LBB5_7
// %bb.1:
	mov	x22, xzr
.LBB5_2:                                // =>This Loop Header: Depth=1
                                        //     Child Loop BB5_3 Depth 2
	mov	x23, xzr
	mov	w24, #8                         // =0x8
.LBB5_3:                                //   Parent Loop BB5_2 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	bl	rand
	and	w8, w0, #0xff
	subs	x24, x24, #1
	orr	x23, x8, x23, lsl #8
	b.ne	.LBB5_3
// %bb.4:                               //   in Loop: Header=BB5_2 Depth=1
	str	x23, [x20, x22, lsl #3]
	add	x22, x22, #1
	cmp	x22, x21
	b.ne	.LBB5_2
	b	.LBB5_6
.LBB5_5:                                //   in Loop: Header=BB5_6 Depth=1
	sub	x21, x21, #1
	cbz	x21, .LBB5_8
.LBB5_6:                                // =>This Inner Loop Header: Depth=1
	ldr	x8, [x19, x21, lsl #3]
	cbz	x8, .LBB5_5
	b	.LBB5_8
.LBB5_7:
	mov	x21, xzr
.LBB5_8:
	str	x21, [x19]
	ldp	x20, x19, [sp, #48]             // 16-byte Folded Reload
	ldp	x22, x21, [sp, #32]             // 16-byte Folded Reload
	ldp	x24, x23, [sp, #16]             // 16-byte Folded Reload
	ldp	x29, x30, [sp], #64             // 16-byte Folded Reload
	ret
.Lfunc_end5:
	.size	BigInt_random, .Lfunc_end5-BigInt_random
                                        // -- End function
	.globl	BigInt_writeHex                 // -- Begin function BigInt_writeHex
	.p2align	2
	.type	BigInt_writeHex,@function
BigInt_writeHex:                        // @BigInt_writeHex
// %bb.0:
	stp	x29, x30, [sp, #-48]!           // 16-byte Folded Spill
	ldr	x8, [x1]
	stp	x20, x19, [sp, #32]             // 16-byte Folded Spill
	mov	x19, x0
	stp	x22, x21, [sp, #16]             // 16-byte Folded Spill
	mov	x29, sp
	cbz	x8, .LBB6_5
// %bb.1:
	cmp	x8, #1
	b.lt	.LBB6_4
// %bb.2:
	add	x21, x1, x8, lsl #3
	add	x22, x8, #1
	adrp	x20, .L.str
	add	x20, x20, :lo12:.L.str
.LBB6_3:                                // =>This Inner Loop Header: Depth=1
	ldr	x2, [x21], #-8
	mov	x0, x19
	mov	x1, x20
	bl	fprintf
	sub	x22, x22, #1
	cmp	x22, #1
	b.gt	.LBB6_3
.LBB6_4:
	ldp	x20, x19, [sp, #32]             // 16-byte Folded Reload
	ldp	x22, x21, [sp, #16]             // 16-byte Folded Reload
	ldp	x29, x30, [sp], #48             // 16-byte Folded Reload
	ret
.LBB6_5:
	mov	x0, x19
	ldp	x20, x19, [sp, #32]             // 16-byte Folded Reload
	ldp	x22, x21, [sp, #16]             // 16-byte Folded Reload
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	x2, xzr
	ldp	x29, x30, [sp], #48             // 16-byte Folded Reload
	b	fprintf
.Lfunc_end6:
	.size	BigInt_writeHex, .Lfunc_end6-BigInt_writeHex
                                        // -- End function
	.globl	BigInt_writeHexAbbrev           // -- Begin function BigInt_writeHexAbbrev
	.p2align	2
	.type	BigInt_writeHexAbbrev,@function
BigInt_writeHexAbbrev:                  // @BigInt_writeHexAbbrev
// %bb.0:
	stp	x29, x30, [sp, #-32]!           // 16-byte Folded Spill
	ldr	x2, [x1]
	stp	x20, x19, [sp, #16]             // 16-byte Folded Spill
	mov	x29, sp
	cbz	x2, .LBB7_7
// %bb.1:
	cmp	x2, #2
	b.eq	.LBB7_4
// %bb.2:
	cmp	x2, #1
	b.ne	.LBB7_5
// %bb.3:
	ldr	x2, [x1, #8]
	b	.LBB7_7
.LBB7_4:
	ldr	x2, [x1, #16]
	adrp	x8, .L.str
	add	x8, x8, :lo12:.L.str
	mov	x20, x1
	mov	x1, x8
	mov	x19, x0
	bl	fprintf
	b	.LBB7_6
.LBB7_5:
	add	x8, x1, #8
	mov	x20, x1
	mov	x19, x0
	add	x8, x8, x2, lsl #3
	ldur	x2, [x8, #-8]
	adrp	x8, .L.str
	add	x8, x8, :lo12:.L.str
	mov	x1, x8
	bl	fprintf
	adrp	x1, .L.str.1
	add	x1, x1, :lo12:.L.str.1
	mov	x0, x19
	bl	fprintf
.LBB7_6:
	ldr	x2, [x20, #8]
	mov	x0, x19
.LBB7_7:
	ldp	x20, x19, [sp, #16]             // 16-byte Folded Reload
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	ldp	x29, x30, [sp], #32             // 16-byte Folded Reload
	b	fprintf
.Lfunc_end7:
	.size	BigInt_writeHexAbbrev, .Lfunc_end7-BigInt_writeHexAbbrev
                                        // -- End function
	.globl	main                            // -- Begin function main
	.p2align	2
	.type	main,@function
main:                                   // @main
// %bb.0:
	sub	sp, sp, #112
	stp	x29, x30, [sp, #16]             // 16-byte Folded Spill
	add	x29, sp, #16
	adrp	x0, .L.str.2
	add	x0, x0, :lo12:.L.str.2
	sub	x1, x29, #4
	stp	x28, x27, [sp, #32]             // 16-byte Folded Spill
	stp	x26, x25, [sp, #48]             // 16-byte Folded Spill
	stp	x24, x23, [sp, #64]             // 16-byte Folded Spill
	stp	x22, x21, [sp, #80]             // 16-byte Folded Spill
	stp	x20, x19, [sp, #96]             // 16-byte Folded Spill
	bl	scanf
	cmp	w0, #1
	b.eq	.LBB8_2
// %bb.1:
	adrp	x1, .L.str.3
	add	x1, x1, :lo12:.L.str.3
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_2:
	ldur	w8, [x29, #-4]
	tbz	w8, #31, .LBB8_4
// %bb.3:
	adrp	x1, .L.str.4
	add	x1, x1, :lo12:.L.str.4
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_4:
	adrp	x0, .L.str.5
	add	x0, x0, :lo12:.L.str.5
	bl	printf
	bl	clock
	ldursw	x21, [x29, #-4]
	mov	w1, #8                          // =0x8
	mov	x19, x0
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	cmp	w21, #1
	b.gt	.LBB8_14
// %bb.5:
	bl	calloc
	mov	x20, x0
	cbz	x0, .LBB8_8
// %bb.6:
	cbz	w21, .LBB8_8
// %bb.7:
	mov	w8, #1                          // =0x1
	stp	x8, x21, [x20]
.LBB8_8:
	cbnz	x20, .LBB8_10
// %bb.9:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_10:
	adrp	x0, .L.str.7
	add	x0, x0, :lo12:.L.str.7
	mov	w1, w21
	bl	printf
	ldr	x8, [x20]
	cbz	x8, .LBB8_30
// %bb.11:
	cmp	x8, #1
	b.lt	.LBB8_31
// %bb.12:
	add	x22, x20, x8, lsl #3
	add	x23, x8, #1
	adrp	x21, .L.str
	add	x21, x21, :lo12:.L.str
.LBB8_13:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x22], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	fprintf
	sub	x23, x23, #1
	cmp	x23, #1
	b.gt	.LBB8_13
	b	.LBB8_31
.LBB8_14:
	bl	calloc
	mov	x23, x0
	cbnz	x0, .LBB8_16
// %bb.15:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_16:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x22, x0
	cbz	x0, .LBB8_18
// %bb.17:
	mov	w8, #1                          // =0x1
	stp	x8, x8, [x22]
.LBB8_18:
	cbnz	x22, .LBB8_20
// %bb.19:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_20:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x26, x0
	cbnz	x0, .LBB8_22
// %bb.21:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_22:
	cmp	w21, #2
	mov	w8, #2                          // =0x2
	adrp	x25, .L.str.8
	add	x25, x25, :lo12:.L.str.8
	csel	w8, w21, w8, gt
	sub	w27, w8, #1
	b	.LBB8_24
.LBB8_23:                               //   in Loop: Header=BB8_24 Depth=1
	subs	w27, w27, #1
	mov	x26, x24
	mov	x23, x20
	b.eq	.LBB8_26
.LBB8_24:                               // =>This Inner Loop Header: Depth=1
	mov	x20, x22
	mov	x1, x23
	mov	x2, x26
	mov	x0, x20
	mov	x24, x23
	mov	x22, x26
	bl	BigInt_add
	cbnz	w0, .LBB8_23
// %bb.25:                              //   in Loop: Header=BB8_24 Depth=1
	mov	w0, #2                          // =0x2
	mov	x1, x25
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
	b	.LBB8_23
.LBB8_26:
	adrp	x0, .L.str.7
	add	x0, x0, :lo12:.L.str.7
	mov	w1, w21
	bl	printf
	ldr	x8, [x22]
	cbz	x8, .LBB8_32
// %bb.27:
	cmp	x8, #1
	b.lt	.LBB8_33
// %bb.28:
	add	x23, x22, x8, lsl #3
	add	x25, x8, #1
	adrp	x21, .L.str
	add	x21, x21, :lo12:.L.str
.LBB8_29:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	fprintf
	sub	x25, x25, #1
	cmp	x25, #1
	b.gt	.LBB8_29
	b	.LBB8_33
.LBB8_30:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_31:
	mov	w0, #10                         // =0xa
	bl	putchar
	b	.LBB8_34
.LBB8_32:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_33:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x24
	bl	free
	mov	x0, x22
	bl	free
.LBB8_34:
	mov	x0, x20
	bl	free
	bl	clock
	mov	x8, #13531                      // =0x34db
	sub	x9, x0, x19
	adrp	x1, .L.str.6
	add	x1, x1, :lo12:.L.str.6
	movk	x8, #55222, lsl #16
	mov	w0, #2                          // =0x2
	movk	x8, #56962, lsl #32
	movk	x8, #17179, lsl #48
	smulh	x8, x9, x8
	asr	x10, x8, #18
	add	x2, x10, x8, lsr #63
	mov	w8, #16960                      // =0x4240
	movk	w8, #15, lsl #16
	msub	x3, x2, x8, x9
	bl	fprintf
	adrp	x0, .L.str.5
	add	x0, x0, :lo12:.L.str.5
	bl	printf
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_36
// %bb.35:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_36:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_38
// %bb.37:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_38:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_40
// %bb.39:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_40:
	adrp	x0, .L.str.10
	add	x0, x0, :lo12:.L.str.10
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_45
// %bb.41:
	ldr	x8, [x21]
	cbz	x8, .LBB8_46
// %bb.42:
	cmp	x8, #1
	b.lt	.LBB8_47
// %bb.43:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_44:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_44
	b	.LBB8_47
.LBB8_45:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_47
.LBB8_46:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_47:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_49
// %bb.48:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_49:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_51
// %bb.50:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_51:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_53
// %bb.52:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_53:
	adrp	x1, .L.str.12
	add	x1, x1, :lo12:.L.str.12
	mov	x0, x21
	bl	BigInt_assignFromHexStr
	adrp	x0, .L.str.13
	add	x0, x0, :lo12:.L.str.13
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_58
// %bb.54:
	ldr	x8, [x21]
	cbz	x8, .LBB8_59
// %bb.55:
	cmp	x8, #1
	b.lt	.LBB8_60
// %bb.56:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_57:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_57
	b	.LBB8_60
.LBB8_58:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_60
.LBB8_59:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_60:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x1, .L.str.12
	add	x1, x1, :lo12:.L.str.12
	mov	x0, x19
	bl	BigInt_assignFromHexStr
	adrp	x1, .L.str.14
	add	x1, x1, :lo12:.L.str.14
	mov	x0, x20
	bl	BigInt_assignFromHexStr
	adrp	x0, .L.str.15
	add	x0, x0, :lo12:.L.str.15
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x21
	mov	x2, x20
	bl	BigInt_add
	cbz	w0, .LBB8_65
// %bb.61:
	ldr	x8, [x20]
	cbz	x8, .LBB8_66
// %bb.62:
	cmp	x8, #1
	b.lt	.LBB8_67
// %bb.63:
	add	x23, x20, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_64:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_64
	b	.LBB8_67
.LBB8_65:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_67
.LBB8_66:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_67:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbz	x0, .LBB8_69
// %bb.68:
	mov	w8, #1                          // =0x1
	mov	x9, #-2                         // =0xfffffffffffffffe
	stp	x8, x9, [x19]
.LBB8_69:
	cbnz	x19, .LBB8_71
// %bb.70:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_71:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_73
// %bb.72:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_73:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_75
// %bb.74:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_75:
	adrp	x0, .L.str.16
	add	x0, x0, :lo12:.L.str.16
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_80
// %bb.76:
	ldr	x8, [x21]
	cbz	x8, .LBB8_81
// %bb.77:
	cmp	x8, #1
	b.lt	.LBB8_82
// %bb.78:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_79:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_79
	b	.LBB8_82
.LBB8_80:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_82
.LBB8_81:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_82:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.17
	add	x0, x0, :lo12:.L.str.17
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_87
// %bb.83:
	ldr	x8, [x21]
	cbz	x8, .LBB8_88
// %bb.84:
	cmp	x8, #1
	b.lt	.LBB8_89
// %bb.85:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_86:                               // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_86
	b	.LBB8_89
.LBB8_87:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_89
.LBB8_88:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_89:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbz	x0, .LBB8_91
// %bb.90:
	mov	w8, #1                          // =0x1
	mov	x9, #-2                         // =0xfffffffffffffffe
	stp	x8, x9, [x19]
.LBB8_91:
	cbnz	x19, .LBB8_93
// %bb.92:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_93:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbz	x0, .LBB8_95
// %bb.94:
	mov	w8, #1                          // =0x1
	stp	x8, x8, [x20]
.LBB8_95:
	cbnz	x20, .LBB8_97
// %bb.96:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_97:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_99
// %bb.98:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_99:
	adrp	x0, .L.str.18
	add	x0, x0, :lo12:.L.str.18
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_104
// %bb.100:
	ldr	x8, [x21]
	cbz	x8, .LBB8_105
// %bb.101:
	cmp	x8, #1
	b.lt	.LBB8_106
// %bb.102:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_103:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_103
	b	.LBB8_106
.LBB8_104:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_106
.LBB8_105:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_106:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.19
	add	x0, x0, :lo12:.L.str.19
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_111
// %bb.107:
	ldr	x8, [x21]
	cbz	x8, .LBB8_112
// %bb.108:
	cmp	x8, #1
	b.lt	.LBB8_113
// %bb.109:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_110:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_110
	b	.LBB8_113
.LBB8_111:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_113
.LBB8_112:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_113:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbz	x0, .LBB8_115
// %bb.114:
	mov	w8, #1                          // =0x1
	mov	x9, #-1                         // =0xffffffffffffffff
	stp	x8, x9, [x19]
.LBB8_115:
	cbnz	x19, .LBB8_117
// %bb.116:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_117:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_119
// %bb.118:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_119:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_121
// %bb.120:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_121:
	adrp	x0, .L.str.20
	add	x0, x0, :lo12:.L.str.20
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_126
// %bb.122:
	ldr	x8, [x21]
	cbz	x8, .LBB8_127
// %bb.123:
	cmp	x8, #1
	b.lt	.LBB8_128
// %bb.124:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_125:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_125
	b	.LBB8_128
.LBB8_126:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_128
.LBB8_127:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_128:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.21
	add	x0, x0, :lo12:.L.str.21
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_133
// %bb.129:
	ldr	x8, [x21]
	cbz	x8, .LBB8_134
// %bb.130:
	cmp	x8, #1
	b.lt	.LBB8_135
// %bb.131:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_132:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_132
	b	.LBB8_135
.LBB8_133:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_135
.LBB8_134:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_135:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbz	x0, .LBB8_137
// %bb.136:
	mov	w8, #1                          // =0x1
	mov	x9, #-1                         // =0xffffffffffffffff
	stp	x8, x9, [x19]
.LBB8_137:
	cbnz	x19, .LBB8_139
// %bb.138:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_139:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbz	x0, .LBB8_141
// %bb.140:
	mov	w8, #1                          // =0x1
	stp	x8, x8, [x20]
.LBB8_141:
	cbnz	x20, .LBB8_143
// %bb.142:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_143:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_145
// %bb.144:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_145:
	adrp	x0, .L.str.22
	add	x0, x0, :lo12:.L.str.22
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_150
// %bb.146:
	ldr	x8, [x21]
	cbz	x8, .LBB8_151
// %bb.147:
	cmp	x8, #1
	b.lt	.LBB8_152
// %bb.148:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_149:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_149
	b	.LBB8_152
.LBB8_150:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_152
.LBB8_151:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_152:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.23
	add	x0, x0, :lo12:.L.str.23
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_157
// %bb.153:
	ldr	x8, [x21]
	cbz	x8, .LBB8_158
// %bb.154:
	cmp	x8, #1
	b.lt	.LBB8_159
// %bb.155:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_156:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_156
	b	.LBB8_159
.LBB8_157:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_159
.LBB8_158:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_159:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_161
// %bb.160:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_161:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbz	x0, .LBB8_163
// %bb.162:
	mov	w8, #1                          // =0x1
	mov	x9, #-1                         // =0xffffffffffffffff
	stp	x8, x9, [x20]
.LBB8_163:
	cbnz	x20, .LBB8_165
// %bb.164:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_165:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_167
// %bb.166:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_167:
	adrp	x1, .L.str.24
	add	x1, x1, :lo12:.L.str.24
	mov	x0, x19
	bl	BigInt_assignFromHexStr
	adrp	x0, .L.str.25
	add	x0, x0, :lo12:.L.str.25
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_172
// %bb.168:
	ldr	x8, [x21]
	cbz	x8, .LBB8_173
// %bb.169:
	cmp	x8, #1
	b.lt	.LBB8_174
// %bb.170:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_171:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_171
	b	.LBB8_174
.LBB8_172:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_174
.LBB8_173:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_174:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.26
	add	x0, x0, :lo12:.L.str.26
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_179
// %bb.175:
	ldr	x8, [x21]
	cbz	x8, .LBB8_180
// %bb.176:
	cmp	x8, #1
	b.lt	.LBB8_181
// %bb.177:
	add	x23, x21, x8, lsl #3
	add	x24, x8, #1
	adrp	x22, .L.str
	add	x22, x22, :lo12:.L.str
.LBB8_178:                              // =>This Inner Loop Header: Depth=1
	ldr	x2, [x23], #-8
	mov	w0, #1                          // =0x1
	mov	x1, x22
	bl	fprintf
	sub	x24, x24, #1
	cmp	x24, #1
	b.gt	.LBB8_178
	b	.LBB8_181
.LBB8_179:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_181
.LBB8_180:
	adrp	x1, .L.str
	add	x1, x1, :lo12:.L.str
	mov	w0, #1                          // =0x1
	mov	x2, xzr
	bl	fprintf
.LBB8_181:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_183
// %bb.182:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_183:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_185
// %bb.184:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_185:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_187
// %bb.186:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_187:
	mov	w10, #8                         // =0x8
	mov	w8, #8                          // =0x8
	mov	x9, #-1                         // =0xffffffffffffffff
	movk	w10, #4, lsl #16
.LBB8_188:                              // =>This Inner Loop Header: Depth=1
	str	x9, [x19, x8]
	add	x8, x8, #8
	cmp	x8, x10
	b.ne	.LBB8_188
// %bb.189:
	mov	w8, #32768                      // =0x8000
	adrp	x0, .L.str.27
	add	x0, x0, :lo12:.L.str.27
	str	x8, [x19]
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_191
// %bb.190:
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_192
.LBB8_191:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_192:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.28
	add	x0, x0, :lo12:.L.str.28
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_194
// %bb.193:
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_195
.LBB8_194:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_195:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_197
// %bb.196:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_197:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbz	x0, .LBB8_199
// %bb.198:
	mov	w8, #1                          // =0x1
	stp	x8, x8, [x20]
.LBB8_199:
	cbnz	x20, .LBB8_201
// %bb.200:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_201:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_203
// %bb.202:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_203:
	mov	w10, #8                         // =0x8
	mov	w8, #8                          // =0x8
	mov	x9, #-1                         // =0xffffffffffffffff
	movk	w10, #4, lsl #16
.LBB8_204:                              // =>This Inner Loop Header: Depth=1
	str	x9, [x19, x8]
	add	x8, x8, #8
	cmp	x8, x10
	b.ne	.LBB8_204
// %bb.205:
	mov	w8, #32768                      // =0x8000
	adrp	x0, .L.str.29
	add	x0, x0, :lo12:.L.str.29
	str	x8, [x19]
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_207
// %bb.206:
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_208
.LBB8_207:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_208:
	mov	w0, #10                         // =0xa
	bl	putchar
	adrp	x0, .L.str.30
	add	x0, x0, :lo12:.L.str.30
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x20
	mov	x1, x19
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_210
// %bb.209:
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_211
.LBB8_210:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_211:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_213
// %bb.212:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_213:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_215
// %bb.214:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_215:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_217
// %bb.216:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_217:
	mov	w10, #8                         // =0x8
	mov	w8, #8                          // =0x8
	mov	x9, #-1                         // =0xffffffffffffffff
	movk	w10, #4, lsl #16
.LBB8_218:                              // =>This Inner Loop Header: Depth=1
	str	x9, [x19, x8]
	add	x8, x8, #8
	cmp	x8, x10
	b.ne	.LBB8_218
// %bb.219:
	mov	w8, #32768                      // =0x8000
	mov	w10, #8                         // =0x8
	mov	x9, #-1                         // =0xffffffffffffffff
	str	x8, [x19]
	mov	w8, #8                          // =0x8
	movk	w10, #4, lsl #16
.LBB8_220:                              // =>This Inner Loop Header: Depth=1
	str	x9, [x20, x8]
	add	x8, x8, #8
	cmp	x8, x10
	b.ne	.LBB8_220
// %bb.221:
	mov	w8, #32768                      // =0x8000
	adrp	x0, .L.str.31
	add	x0, x0, :lo12:.L.str.31
	str	x8, [x20]
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_223
// %bb.222:
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_224
.LBB8_223:
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_224:
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	adrp	x0, .L.str.5
	add	x0, x0, :lo12:.L.str.5
	bl	printf
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x19, x0
	cbnz	x0, .LBB8_226
// %bb.225:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_226:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x20, x0
	cbnz	x0, .LBB8_228
// %bb.227:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_228:
	mov	w1, #8                          // =0x8
	mov	w0, #1                          // =0x1
	movk	w1, #4, lsl #16
	bl	calloc
	mov	x21, x0
	cbnz	x0, .LBB8_230
// %bb.229:
	adrp	x1, .L.str.9
	add	x1, x1, :lo12:.L.str.9
	mov	w0, #2                          // =0x2
	bl	fprintf
	mov	w0, #1                          // =0x1
	bl	exit
.LBB8_230:
	mov	w22, wzr
	add	x23, x19, #8
	add	x25, x20, #8
	add	x27, x21, #8
	b	.LBB8_233
.LBB8_231:                              //   in Loop: Header=BB8_233 Depth=1
	mov	w0, #1                          // =0x1
	mov	x1, x20
	bl	BigInt_writeHexAbbrev
.LBB8_232:                              //   in Loop: Header=BB8_233 Depth=1
	mov	w0, #10                         // =0xa
	bl	putchar
	add	w22, w22, #1
	cmp	w22, #20
	b.eq	.LBB8_278
.LBB8_233:                              // =>This Loop Header: Depth=1
                                        //     Child Loop BB8_235 Depth 2
                                        //       Child Loop BB8_236 Depth 3
                                        //     Child Loop BB8_238 Depth 2
                                        //     Child Loop BB8_243 Depth 2
                                        //       Child Loop BB8_244 Depth 3
                                        //     Child Loop BB8_246 Depth 2
                                        //     Child Loop BB8_251 Depth 2
                                        //       Child Loop BB8_252 Depth 3
                                        //     Child Loop BB8_254 Depth 2
                                        //     Child Loop BB8_262 Depth 2
                                        //       Child Loop BB8_263 Depth 3
                                        //     Child Loop BB8_265 Depth 2
                                        //     Child Loop BB8_270 Depth 2
                                        //       Child Loop BB8_271 Depth 3
                                        //     Child Loop BB8_273 Depth 2
	mov	x0, x23
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	str	w22, [sp, #8]                   // 4-byte Folded Spill
	str	xzr, [x19]
	bl	memset
	bl	rand
	ands	w26, w0, #0x7fff
	b.eq	.LBB8_240
// %bb.234:                             //   in Loop: Header=BB8_233 Depth=1
	mov	x24, xzr
.LBB8_235:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Loop Header: Depth=2
                                        //       Child Loop BB8_236 Depth 3
	mov	x28, xzr
	mov	w22, #8                         // =0x8
.LBB8_236:                              //   Parent Loop BB8_233 Depth=1
                                        //     Parent Loop BB8_235 Depth=2
                                        // =>    This Inner Loop Header: Depth=3
	bl	rand
	and	w8, w0, #0xff
	subs	x22, x22, #1
	orr	x28, x8, x28, lsl #8
	b.ne	.LBB8_236
// %bb.237:                             //   in Loop: Header=BB8_235 Depth=2
	str	x28, [x23, x24, lsl #3]
	add	x24, x24, #1
	cmp	x24, x26
	b.ne	.LBB8_235
.LBB8_238:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x8, [x19, x26, lsl #3]
	cbnz	x8, .LBB8_241
// %bb.239:                             //   in Loop: Header=BB8_238 Depth=2
	sub	x26, x26, #1
	cbnz	x26, .LBB8_238
	b	.LBB8_241
.LBB8_240:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x26, xzr
.LBB8_241:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x0, x25
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	str	x26, [x19]
	str	xzr, [x20]
	bl	memset
	bl	rand
	ands	w26, w0, #0x7fff
	b.eq	.LBB8_248
// %bb.242:                             //   in Loop: Header=BB8_233 Depth=1
	mov	x24, xzr
.LBB8_243:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Loop Header: Depth=2
                                        //       Child Loop BB8_244 Depth 3
	mov	x28, xzr
	mov	w22, #8                         // =0x8
.LBB8_244:                              //   Parent Loop BB8_233 Depth=1
                                        //     Parent Loop BB8_243 Depth=2
                                        // =>    This Inner Loop Header: Depth=3
	bl	rand
	and	w8, w0, #0xff
	subs	x22, x22, #1
	orr	x28, x8, x28, lsl #8
	b.ne	.LBB8_244
// %bb.245:                             //   in Loop: Header=BB8_243 Depth=2
	str	x28, [x25, x24, lsl #3]
	add	x24, x24, #1
	cmp	x24, x26
	b.ne	.LBB8_243
.LBB8_246:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x8, [x20, x26, lsl #3]
	cbnz	x8, .LBB8_249
// %bb.247:                             //   in Loop: Header=BB8_246 Depth=2
	sub	x26, x26, #1
	cbnz	x26, .LBB8_246
	b	.LBB8_249
.LBB8_248:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x26, xzr
.LBB8_249:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x0, x27
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	str	x26, [x20]
	str	xzr, [x21]
	bl	memset
	bl	rand
	ands	w26, w0, #0x7fff
	b.eq	.LBB8_256
// %bb.250:                             //   in Loop: Header=BB8_233 Depth=1
	mov	x24, xzr
.LBB8_251:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Loop Header: Depth=2
                                        //       Child Loop BB8_252 Depth 3
	mov	x28, xzr
	mov	w22, #8                         // =0x8
.LBB8_252:                              //   Parent Loop BB8_233 Depth=1
                                        //     Parent Loop BB8_251 Depth=2
                                        // =>    This Inner Loop Header: Depth=3
	bl	rand
	and	w8, w0, #0xff
	subs	x22, x22, #1
	orr	x28, x8, x28, lsl #8
	b.ne	.LBB8_252
// %bb.253:                             //   in Loop: Header=BB8_251 Depth=2
	str	x28, [x27, x24, lsl #3]
	add	x24, x24, #1
	cmp	x24, x26
	b.ne	.LBB8_251
.LBB8_254:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x8, [x21, x26, lsl #3]
	cbnz	x8, .LBB8_257
// %bb.255:                             //   in Loop: Header=BB8_254 Depth=2
	sub	x26, x26, #1
	cbnz	x26, .LBB8_254
	b	.LBB8_257
.LBB8_256:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x26, xzr
.LBB8_257:                              //   in Loop: Header=BB8_233 Depth=1
	ldr	w1, [sp, #8]                    // 4-byte Folded Reload
	adrp	x0, .L.str.32
	add	x0, x0, :lo12:.L.str.32
	str	x26, [x21]
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x20
	mov	x2, x21
	bl	BigInt_add
	cbz	w0, .LBB8_259
// %bb.258:                             //   in Loop: Header=BB8_233 Depth=1
	mov	w0, #1                          // =0x1
	mov	x1, x21
	bl	BigInt_writeHexAbbrev
	b	.LBB8_260
.LBB8_259:                              //   in Loop: Header=BB8_233 Depth=1
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
.LBB8_260:                              //   in Loop: Header=BB8_233 Depth=1
	mov	w0, #10                         // =0xa
	bl	putchar
	mov	x0, x23
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	str	xzr, [x19]
	bl	memset
	bl	rand
	ands	w26, w0, #0x7fff
	b.eq	.LBB8_267
// %bb.261:                             //   in Loop: Header=BB8_233 Depth=1
	mov	x24, xzr
.LBB8_262:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Loop Header: Depth=2
                                        //       Child Loop BB8_263 Depth 3
	mov	x28, xzr
	mov	w22, #8                         // =0x8
.LBB8_263:                              //   Parent Loop BB8_233 Depth=1
                                        //     Parent Loop BB8_262 Depth=2
                                        // =>    This Inner Loop Header: Depth=3
	bl	rand
	and	w8, w0, #0xff
	subs	x22, x22, #1
	orr	x28, x8, x28, lsl #8
	b.ne	.LBB8_263
// %bb.264:                             //   in Loop: Header=BB8_262 Depth=2
	str	x28, [x23, x24, lsl #3]
	add	x24, x24, #1
	cmp	x24, x26
	b.ne	.LBB8_262
.LBB8_265:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x8, [x19, x26, lsl #3]
	cbnz	x8, .LBB8_268
// %bb.266:                             //   in Loop: Header=BB8_265 Depth=2
	sub	x26, x26, #1
	cbnz	x26, .LBB8_265
	b	.LBB8_268
.LBB8_267:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x26, xzr
.LBB8_268:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x0, x25
	mov	w1, wzr
	mov	w2, #262144                     // =0x40000
	str	x26, [x19]
	str	xzr, [x20]
	bl	memset
	bl	rand
	ands	w26, w0, #0x7fff
	b.eq	.LBB8_275
// %bb.269:                             //   in Loop: Header=BB8_233 Depth=1
	mov	x24, xzr
.LBB8_270:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Loop Header: Depth=2
                                        //       Child Loop BB8_271 Depth 3
	mov	x28, xzr
	mov	w22, #8                         // =0x8
.LBB8_271:                              //   Parent Loop BB8_233 Depth=1
                                        //     Parent Loop BB8_270 Depth=2
                                        // =>    This Inner Loop Header: Depth=3
	bl	rand
	and	w8, w0, #0xff
	subs	x22, x22, #1
	orr	x28, x8, x28, lsl #8
	b.ne	.LBB8_271
// %bb.272:                             //   in Loop: Header=BB8_270 Depth=2
	str	x28, [x25, x24, lsl #3]
	add	x24, x24, #1
	cmp	x24, x26
	b.ne	.LBB8_270
.LBB8_273:                              //   Parent Loop BB8_233 Depth=1
                                        // =>  This Inner Loop Header: Depth=2
	ldr	x8, [x20, x26, lsl #3]
	cbnz	x8, .LBB8_276
// %bb.274:                             //   in Loop: Header=BB8_273 Depth=2
	sub	x26, x26, #1
	cbnz	x26, .LBB8_273
	b	.LBB8_276
.LBB8_275:                              //   in Loop: Header=BB8_233 Depth=1
	mov	x26, xzr
.LBB8_276:                              //   in Loop: Header=BB8_233 Depth=1
	ldr	w22, [sp, #8]                   // 4-byte Folded Reload
	adrp	x0, .L.str.33
	add	x0, x0, :lo12:.L.str.33
	str	x26, [x20]
	mov	w1, w22
	bl	printf
	mov	w0, #1                          // =0x1
	bl	fflush
	mov	x0, x19
	mov	x1, x21
	mov	x2, x20
	bl	BigInt_add
	cbnz	w0, .LBB8_231
// %bb.277:                             //   in Loop: Header=BB8_233 Depth=1
	adrp	x0, .L.str.11
	add	x0, x0, :lo12:.L.str.11
	bl	printf
	b	.LBB8_232
.LBB8_278:
	mov	x0, x21
	bl	free
	mov	x0, x20
	bl	free
	mov	x0, x19
	bl	free
	adrp	x0, .L.str.5
	add	x0, x0, :lo12:.L.str.5
	bl	printf
	ldp	x20, x19, [sp, #96]             // 16-byte Folded Reload
	mov	w0, wzr
	ldp	x22, x21, [sp, #80]             // 16-byte Folded Reload
	ldp	x24, x23, [sp, #64]             // 16-byte Folded Reload
	ldp	x26, x25, [sp, #48]             // 16-byte Folded Reload
	ldp	x28, x27, [sp, #32]             // 16-byte Folded Reload
	ldp	x29, x30, [sp, #16]             // 16-byte Folded Reload
	add	sp, sp, #112
	ret
.Lfunc_end8:
	.size	main, .Lfunc_end8-main
                                        // -- End function
	.type	iRandSeeded,@object             // @iRandSeeded
	.type	auRandState,@object             // @auRandState
	.type	iRandFront,@object              // @iRandFront
	.type	iRandRear,@object               // @iRandRear
	.type	.L.str,@object                  // @.str
	.section	.rodata
.L.str:
	.asciz	"%016lx"
	.size	.L.str, 7

	.type	.L.str.1,@object                // @.str.1
.L.str.1:
	.asciz	"..."
	.size	.L.str.1, 4

	.type	.L.str.2,@object                // @.str.2
.L.str.2:
	.asciz	"%d"
	.size	.L.str.2, 3

	.type	.L.str.3,@object                // @.str.3
.L.str.3:
	.asciz	"Argument must be an integer\n"
	.size	.L.str.3, 29

	.type	.L.str.4,@object                // @.str.4
.L.str.4:
	.asciz	"Argument must be non-negative\n"
	.size	.L.str.4, 31

	.type	.L.str.5,@object                // @.str.5
.L.str.5:
	.asciz	"------------------------------------------------\n"
	.size	.L.str.5, 50

	.type	.L.str.6,@object                // @.str.6
.L.str.6:
	.asciz	"CPU time:  %ld.%06ld seconds\n"
	.size	.L.str.6, 30

	.type	.L.str.7,@object                // @.str.7
.L.str.7:
	.asciz	"Fibonacci number %d:\n"
	.size	.L.str.7, 22

	.type	.L.str.8,@object                // @.str.8
.L.str.8:
	.asciz	"Addition overflow\n"
	.size	.L.str.8, 19

	.type	.L.str.9,@object                // @.str.9
.L.str.9:
	.asciz	"Memory allocation error\n"
	.size	.L.str.9, 25

	.type	.L.str.10,@object               // @.str.10
.L.str.10:
	.asciz	"Boundary test 1: "
	.size	.L.str.10, 18

	.type	.L.str.11,@object               // @.str.11
.L.str.11:
	.asciz	"Addition overflow"
	.size	.L.str.11, 18

	.type	.L.str.12,@object               // @.str.12
.L.str.12:
	.asciz	"100000000"
	.size	.L.str.12, 10

	.type	.L.str.13,@object               // @.str.13
.L.str.13:
	.asciz	"Boundary test 2a: "
	.size	.L.str.13, 19

	.type	.L.str.14,@object               // @.str.14
.L.str.14:
	.asciz	"0"
	.size	.L.str.14, 2

	.type	.L.str.15,@object               // @.str.15
.L.str.15:
	.asciz	"Boundary test 2b: "
	.size	.L.str.15, 19

	.type	.L.str.16,@object               // @.str.16
.L.str.16:
	.asciz	"Boundary test 3a: "
	.size	.L.str.16, 19

	.type	.L.str.17,@object               // @.str.17
.L.str.17:
	.asciz	"Boundary test 3b: "
	.size	.L.str.17, 19

	.type	.L.str.18,@object               // @.str.18
.L.str.18:
	.asciz	"Boundary test 4a: "
	.size	.L.str.18, 19

	.type	.L.str.19,@object               // @.str.19
.L.str.19:
	.asciz	"Boundary test 4b: "
	.size	.L.str.19, 19

	.type	.L.str.20,@object               // @.str.20
.L.str.20:
	.asciz	"Boundary test 5a: "
	.size	.L.str.20, 19

	.type	.L.str.21,@object               // @.str.21
.L.str.21:
	.asciz	"Boundary test 5b: "
	.size	.L.str.21, 19

	.type	.L.str.22,@object               // @.str.22
.L.str.22:
	.asciz	"Boundary test 6a: "
	.size	.L.str.22, 19

	.type	.L.str.23,@object               // @.str.23
.L.str.23:
	.asciz	"Boundary test 6b: "
	.size	.L.str.23, 19

	.type	.L.str.24,@object               // @.str.24
.L.str.24:
	.asciz	"ffffffffffffffff0000000000000001"
	.size	.L.str.24, 33

	.type	.L.str.25,@object               // @.str.25
.L.str.25:
	.asciz	"Boundary test 7a: "
	.size	.L.str.25, 19

	.type	.L.str.26,@object               // @.str.26
.L.str.26:
	.asciz	"Boundary test 7b: "
	.size	.L.str.26, 19

	.type	.L.str.27,@object               // @.str.27
.L.str.27:
	.asciz	"Boundary test 8a: "
	.size	.L.str.27, 19

	.type	.L.str.28,@object               // @.str.28
.L.str.28:
	.asciz	"Boundary test 8b: "
	.size	.L.str.28, 19

	.type	.L.str.29,@object               // @.str.29
.L.str.29:
	.asciz	"Boundary test 9a: "
	.size	.L.str.29, 19

	.type	.L.str.30,@object               // @.str.30
.L.str.30:
	.asciz	"Boundary test 9b: "
	.size	.L.str.30, 19

	.type	.L.str.31,@object               // @.str.31
.L.str.31:
	.asciz	"Boundary test 10: "
	.size	.L.str.31, 19

	.type	.L.str.32,@object               // @.str.32
.L.str.32:
	.asciz	"Stress test %da: "
	.size	.L.str.32, 18

	.type	.L.str.33,@object               // @.str.33
.L.str.33:
	.asciz	"Stress test %db: "
	.size	.L.str.33, 18


	.bss
	.balign	4
iRandSeeded:
	.space	1
	.balign	4
auRandState:
	.space	124
	.balign	4
iRandFront:
	.space	4
	.balign	4
iRandRear:
	.space	4
