/*--------------------------------------------------------------------*/
/* fib.c, bigint.c and the parts of the C library they need, as one   */
/* translation unit, for linking with a student's BigInt_add.         */
/*                                                                    */
/* The client and the BigInt functions are the course's own code      */
/* (github.com/COS217/Assembly, commit 75aa1a7), unchanged except:    */
/*                                                                    */
/*  - n is read from stdin, because the simulator has no command     */
/*    line. The messages for a bad argument are the original ones.   */
/*  - rand() is glibc's algorithm with its default seed, so          */
/*    BigInt_random produces the same numbers it does on armlab.     */
/*  - The CPU time is written with integer arithmetic: printf in     */
/*    the simulator has no %f. CLOCKS_PER_SEC is 1000000, as on      */
/*    Linux, so the digits are the same.                             */
/*  - setrlimit is left out; the simulator bounds a run itself.      */
/*                                                                    */
/* build_harness.py compiles this file to fib.s. Rebuild it after     */
/* changing anything here.                                            */
/*--------------------------------------------------------------------*/

#ifdef NATIVE_CHECK
/* Built natively to produce the expected output of the simulated
   program, with the same rand(). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define rand harnessRand
#else
typedef unsigned long size_t;
typedef struct FILE FILE;
#define NULL ((void *)0)
#define stdout ((FILE *)1)
#define stderr ((FILE *)2)
#define EXIT_FAILURE 1
int printf(const char *pcFormat, ...);
int fprintf(FILE *psFile, const char *pcFormat, ...);
int scanf(const char *pcFormat, ...);
int putchar(int c);
int fflush(FILE *psFile);
void *calloc(size_t uCount, size_t uSize);
void free(void *pv);
void *memset(void *pv, int c, size_t uCount);
void exit(int iStatus);
long clock(void);
#endif

#define ULONG_MAX 0xffffffffffffffffUL
#define CHAR_BIT 8
#define assert(expression) ((void)0)

/*--------------------------------------------------------------------*/
/* bigint.h and bigintprivate.h                                       */
/*--------------------------------------------------------------------*/

typedef struct BigInt *BigInt_T;

enum {MAX_DIGITS = 32768};

struct BigInt
{
   long lLength;
   unsigned long aulDigits[MAX_DIGITS];
};

/* Implemented by the student, in assembly language. */
int BigInt_add(BigInt_T oAddend1, BigInt_T oAddend2, BigInt_T oSum);

/*--------------------------------------------------------------------*/
/* The C library's rand() and isxdigit()                              */
/*--------------------------------------------------------------------*/

/* glibc's additive feedback generator (TYPE_3: degree 31, separation
   3), in the state srand(1) leaves it in. */
static unsigned int auRandState[31];
static int iRandFront;
static int iRandRear;
static int iRandSeeded = 0;

static int randNext(void)
{
   unsigned int uValue;
   auRandState[iRandFront] += auRandState[iRandRear];
   uValue = auRandState[iRandFront];
   iRandFront++;
   if (iRandFront == 31)
      iRandFront = 0;
   iRandRear++;
   if (iRandRear == 31)
      iRandRear = 0;
   return (int)(uValue >> 1);
}

int rand(void)
{
   if (! iRandSeeded)
   {
      int i;
      long lWord = 1;
      auRandState[0] = 1;
      for (i = 1; i < 31; i++)
      {
         long lHigh = lWord / 127773;
         long lLow = lWord % 127773;
         lWord = 16807 * lLow - 2836 * lHigh;
         if (lWord < 0)
            lWord += 2147483647;
         auRandState[i] = (unsigned int)lWord;
      }
      iRandFront = 3;
      iRandRear = 0;
      for (i = 0; i < 310; i++)
         (void)randNext();
      iRandSeeded = 1;
   }
   return randNext();
}

static int isxdigit(int c)
{
   return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f')
      || (c >= 'A' && c <= 'F');
}

/*--------------------------------------------------------------------*/
/* bigint.c                                                           */
/*--------------------------------------------------------------------*/

BigInt_T BigInt_new(unsigned long ulValue)
{
   BigInt_T oBigInt;

   oBigInt = (BigInt_T)calloc(1, sizeof(struct BigInt));
   if (oBigInt == NULL)
      return NULL;

   if (ulValue > 0)
   {
      oBigInt->lLength = 1;
      oBigInt->aulDigits[0] = ulValue;
   }

   return oBigInt;
}

/*--------------------------------------------------------------------*/

void BigInt_free(BigInt_T oBigInt)
{
   assert(oBigInt != NULL);
   free(oBigInt);
}

/*--------------------------------------------------------------------*/

/* Return 1 (TRUE) if and only if pcStr is a string of hexadecimal
   digits. */

static int BigInt_isHexString(const char *pcStr)
{
   assert(pcStr != NULL);
   
   if (*pcStr == '\0')
      return 0;
   for ( ; *pcStr != '\0'; pcStr++)
      if (! isxdigit(*pcStr))
         return 0;
   return 1;
}

/*--------------------------------------------------------------------*/

/* Append the hexadecimal digit ulDigit to oBigInt. */
 
static void BigInt_append(BigInt_T oBigInt, unsigned long ulDigit)
{ 
   const unsigned long BITS_PER_HEX_DIGIT = 4;
   const unsigned long BITS_PER_ULONG = 
      sizeof(unsigned long) * CHAR_BIT; /* 64 */
   
   unsigned long ulCarry;
   unsigned long ulNextCarry;
   long lIndex;
   
   ulCarry = ulDigit;
   for (lIndex = 0; lIndex < oBigInt->lLength; lIndex++)
   {
      ulNextCarry = oBigInt->aulDigits[lIndex] >> 
         (BITS_PER_ULONG - BITS_PER_HEX_DIGIT);
      oBigInt->aulDigits[lIndex] <<= BITS_PER_HEX_DIGIT;
      oBigInt->aulDigits[lIndex] |= ulCarry;
      ulCarry = ulNextCarry;
   }
   
   if (ulCarry != 0)
   {
      oBigInt->aulDigits[lIndex] = ulCarry;
      oBigInt->lLength++;
   }
}

/*--------------------------------------------------------------------*/

int BigInt_assignFromHexStr(BigInt_T oBigInt, const char *pcHexStr)
{
   char cDigit;
   unsigned long ulDigit;

   assert(oBigInt != NULL);
   assert(pcHexStr != NULL);

   /* Validate pcHexStr. */
   if (! BigInt_isHexString(pcHexStr))
      return 0;

   /* Clear oBigInt. */
   oBigInt->lLength = 0;
   memset(oBigInt->aulDigits, 0, MAX_DIGITS * sizeof(unsigned long));
   
   /* One by one append the hexadecimal digits of pcHexStr to oBigInt.*/
   for ( ; *pcHexStr != '\0'; pcHexStr++)
   {
      cDigit = *pcHexStr;
      if ((cDigit >= '0') && (cDigit <= '9'))
         ulDigit = (unsigned long)cDigit - (unsigned long)'0';
      else if ((cDigit >= 'a') && (cDigit <= 'f'))
         ulDigit = (unsigned long)cDigit - (unsigned long)'a' + 0xa;
      else
         ulDigit = (unsigned long)cDigit - (unsigned long)'A' + 0xA;
      BigInt_append(oBigInt, ulDigit);
   }
   
   return 1;
}

/*--------------------------------------------------------------------*/

void BigInt_largest(BigInt_T oBigInt)
{
   long lIndex;
   
   assert(oBigInt != NULL);
   
   for (lIndex = 0; lIndex < MAX_DIGITS; lIndex++)
      oBigInt->aulDigits[lIndex] = ULONG_MAX;
   oBigInt->lLength = MAX_DIGITS;
}

/*--------------------------------------------------------------------*/

/* Return a random unsigned long. */

static unsigned long BigInt_randomUL(void)
{
   const unsigned long BYTE_MASK = 0xFF;
   
   unsigned long ulRandom = 0;
   unsigned long ulRandomByte;
   size_t u;
   
   /* Concatenate the appropriate number of random bytes. */
   for (u = 0; u < sizeof(unsigned long); u++)
   {
      ulRandomByte = (unsigned long)rand() & BYTE_MASK;
      ulRandom = (ulRandom << CHAR_BIT) | ulRandomByte;
   }
      
   return ulRandom;
}

/*--------------------------------------------------------------------*/

void BigInt_random(BigInt_T oBigInt)
{
   long lIndex;
   long lNewLength;

   assert(oBigInt != NULL);

   /* Clear oBigInt. */
   oBigInt->lLength = 0;
   memset(oBigInt->aulDigits, 0, MAX_DIGITS * sizeof(unsigned long));

   /* Choose a random number of digits. */
   lNewLength = (long)(rand() % MAX_DIGITS);
   
   /* Assign random unsigned longs to the digits of oBigInt. */
   for (lIndex = 0; lIndex < lNewLength; lIndex++)
      oBigInt->aulDigits[lIndex] = BigInt_randomUL();
   
   /* Account for the small possibility of leading zeros. */
   for (;;)
   {
      if (lNewLength == 0)
         break;
      if (oBigInt->aulDigits[lNewLength-1] != 0)
         break;
      lNewLength--;
   }
      
   oBigInt->lLength = lNewLength;
}  

/*--------------------------------------------------------------------*/

void BigInt_writeHex(FILE *psFile, BigInt_T oBigInt)
{
   long lIndex;

   assert(psFile != NULL);
   assert(oBigInt != NULL);

   if (oBigInt->lLength == 0)
      fprintf(psFile, "%016lx", 0UL);
   else
   {
      for (lIndex = oBigInt->lLength-1; lIndex >= 0; lIndex--)
         fprintf(psFile, "%016lx", oBigInt->aulDigits[lIndex]);
   }
}

/*--------------------------------------------------------------------*/

void BigInt_writeHexAbbrev(FILE *psFile, BigInt_T oBigInt)
{
   long lLength;

   assert(psFile != NULL);
   assert(oBigInt != NULL);

   lLength = oBigInt->lLength;
   if (lLength == 0)
      fprintf(psFile, "%016lx", 0UL);
   else if (lLength == 1)
      fprintf(psFile, "%016lx", oBigInt->aulDigits[0]);
   else if (lLength == 2)
   {
      fprintf(psFile, "%016lx", oBigInt->aulDigits[1]);
      fprintf(psFile, "%016lx", oBigInt->aulDigits[0]);
   }
   else
   {
      fprintf(psFile, "%016lx", oBigInt->aulDigits[lLength-1]);
      fprintf(psFile, "...");
      fprintf(psFile, "%016lx", oBigInt->aulDigits[0]);
   }
}

/*--------------------------------------------------------------------*/
/* fib.c                                                              */
/*--------------------------------------------------------------------*/

/* Create and return a new BigInt object initialized to ul.  Exit
   with status EXIT_FAILURE if insufficient memory is available. */

static BigInt_T createBigInt(unsigned long ul)
{
   BigInt_T oBigInt = BigInt_new(ul);
   if (oBigInt == NULL)
   {
      fprintf(stderr, "Memory allocation error\n");
      exit(EXIT_FAILURE);
   }
   return oBigInt;
}

/*--------------------------------------------------------------------*/

/* Compute and write fib(iNum) to stdout.  Write the CPU time
   consumed to stderr. */

static void computeFib(int iNum)
{
   int i;
   BigInt_T oFirstPrev;
   BigInt_T oSecondPrev;
   BigInt_T oCurrent;
   BigInt_T oTemp;

   if (iNum < 2)
   {
      BigInt_T oBigInt = createBigInt((unsigned long)iNum);
      printf("Fibonacci number %d:\n", iNum);
      BigInt_writeHex(stdout, oBigInt);
      putchar('\n');
      BigInt_free(oBigInt);
      return;
   }

   oSecondPrev = createBigInt(0);
   oFirstPrev = createBigInt(1);
   oTemp = createBigInt(0);

   oCurrent = NULL;

   for (i = 2; i <= iNum; i++)
   {
      oCurrent = oTemp;
      if (! BigInt_add(oFirstPrev, oSecondPrev, oCurrent))
      {
         fprintf(stderr, "Addition overflow\n");
         exit(EXIT_FAILURE);
      }
      oTemp = oSecondPrev;
      oSecondPrev = oFirstPrev;
      oFirstPrev = oCurrent;
   }

   printf("Fibonacci number %d:\n", iNum);
   BigInt_writeHex(stdout, oCurrent);
   putchar('\n');

   BigInt_free(oTemp);
   BigInt_free(oFirstPrev);
   BigInt_free(oSecondPrev);
}

/*--------------------------------------------------------------------*/

/* Boundary test the BigInt_add function. */

static void boundaryTest(void)
{
   {  /* 0 + 0 */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);

      printf("Boundary test 1: "); 
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* Clear of sum required. */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);
      BigInt_assignFromHexStr(oSum, "100000000");

      /* This addition should clear element 1 of oSum. */
      printf("Boundary test 2a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_assignFromHexStr(oFirst, "100000000");
      BigInt_assignFromHexStr(oSecond, "0");

      /* This addition will fail if element 1 of oSum wasn't cleared. */
      printf("Boundary test 2b: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSum, oSecond))
         BigInt_writeHex(stdout, oSecond);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* fffffffffffffffe + 0, 0 + fffffffffffffffe */

      BigInt_T oFirst = createBigInt(ULONG_MAX - 1);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);

      printf("Boundary test 3a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 3b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* fffffffffffffffe + 1, 1 + fffffffffffffffe */

      BigInt_T oFirst = createBigInt(ULONG_MAX - 1);
      BigInt_T oSecond = createBigInt(1);
      BigInt_T oSum = createBigInt(0);

      printf("Boundary test 4a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 4b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* ffffffffffffffff + 0, 0 + ffffffffffffffff */

      BigInt_T oFirst = createBigInt(ULONG_MAX);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);

      printf("Boundary test 5a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 5b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* ffffffffffffffff + 1, 1 + ffffffffffffffff */

      BigInt_T oFirst = createBigInt(ULONG_MAX);
      BigInt_T oSecond = createBigInt(1);
      BigInt_T oSum = createBigInt(0);

      printf("Boundary test 6a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 6b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* ffffffffffffffff0000000000000001 + ffffffffffffffff,
         ffffffffffffffff + ffffffffffffffff0000000000000001 */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(ULONG_MAX);
      BigInt_T oSum = createBigInt(0);
      BigInt_assignFromHexStr(oFirst,
         "ffffffffffffffff0000000000000001");

      printf("Boundary test 7a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 7b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHex(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* largest possible + 0, 0 + largest possible */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);
      BigInt_largest(oFirst);

      printf("Boundary test 8a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 8b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* largest possible + 1, 1 + largest possible */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(1);
      BigInt_T oSum = createBigInt(0);
      BigInt_largest(oFirst);

      printf("Boundary test 9a: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      printf("Boundary test 9b: ");
      fflush(stdout);
      if (BigInt_add(oSecond, oFirst, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }

   {  /* largest possible + largest possible */

      BigInt_T oFirst = createBigInt(0);
      BigInt_T oSecond = createBigInt(0);
      BigInt_T oSum = createBigInt(0);
      BigInt_largest(oFirst);
      BigInt_largest(oSecond);

      printf("Boundary test 10: ");
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      BigInt_free(oSum);
      BigInt_free(oSecond);
      BigInt_free(oFirst);
   }
}

/*--------------------------------------------------------------------*/

/* Stress test the BigInt_add function. */

static void stressTest(void)
{
   /* The number of stress test additions to perform. */
   enum {STRESS_TEST_COUNT = 20};  /* Arbitrary */

   BigInt_T oFirst;
   BigInt_T oSecond;
   BigInt_T oSum;
   int i;

   /* Create three BigInt objects. */

   oFirst = createBigInt(0);
   oSecond = createBigInt(0);
   oSum = createBigInt(0);

   /* Perform stress tests. */

   for (i = 0; i < STRESS_TEST_COUNT; i++)
   {
      /* Assign random numbers to the three BigInt objects. */
      BigInt_random(oFirst);
      BigInt_random(oSecond);
      BigInt_random(oSum);

      /* Compute and write a sum. */
      printf("Stress test %da: ", i);
      fflush(stdout);
      if (BigInt_add(oFirst, oSecond, oSum))
         BigInt_writeHexAbbrev(stdout, oSum);
      else
         printf("Addition overflow");
      putchar('\n');

      /* Compute and write a sum using the previous sum. */
      BigInt_random(oFirst);
      BigInt_random(oSecond);
      printf("Stress test %db: ", i); 
      fflush(stdout);
      if (BigInt_add(oFirst, oSum, oSecond))
         BigInt_writeHexAbbrev(stdout, oSecond);
      else
         printf("Addition overflow");
      putchar('\n');
   }

   /* Free the BigInt objects. */

   BigInt_free(oSum);
   BigInt_free(oSecond);
   BigInt_free(oFirst);
}

/*--------------------------------------------------------------------*/

/* fib.c's main, with n read from stdin instead of argv[1]. */

int main(void)
{
   int iNum;
   long lInitialClock;
   long lFinalClock;
   long lTicks;

   if (scanf("%d", &iNum) != 1)
   {
      fprintf(stderr, "Argument must be an integer\n");
      exit(EXIT_FAILURE);
   }

   if (iNum < 0)
   {
      fprintf(stderr, "Argument must be non-negative\n");
      exit(EXIT_FAILURE);
   }

   printf("------------------------------------------------\n");

   lInitialClock = (long)clock();
   computeFib(iNum);
   lFinalClock = (long)clock();
   lTicks = lFinalClock - lInitialClock;
   fprintf(stderr, "CPU time:  %ld.%06ld seconds\n",
      lTicks / 1000000, lTicks % 1000000);

   printf("------------------------------------------------\n");

   boundaryTest();

   printf("------------------------------------------------\n");

   stressTest();

   printf("------------------------------------------------\n");

   return 0;
}
