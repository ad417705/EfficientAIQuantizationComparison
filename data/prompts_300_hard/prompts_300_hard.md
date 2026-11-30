# The 300 long, hard test prompts

Source: `data/prompts_300_hard/prompts_300_hard.jsonl` (built by `data/prompts_300_hard/make_prompts_hard.py`). Each prompt is sent as-is; the answer counts as correct if the expected answer appears in the output. Every expected answer is computed by the generator (code is executed, logic puzzles are brute-forced to a unique solution).

Long-context prompts are shortened here: the first 3 log lines are shown, then the question. The JSONL has the full text.

## Multi-step math word problems (60 prompts, about 205 tokens on average)

**1.** _bakery_

```
Q: Ben runs a small bakery and starts Monday morning with 173 loaves of bread on the shelves. Later, the bakery receives a delivery of 15 loaves from a partner bakery. After that, the bakery bakes another 10 loaves. On Tuesday, the bakery bakes another 52 loaves. Ben had worked 94 shifts there that year. Then, the bakery donates 6 loaves to a shelter. On Wednesday, the bakery throws away 59 stale loaves. Shortly after, the bakery donates 50 loaves to a shelter. Then, the bakery bakes another 38 loaves. On Thursday, the bakery bakes another 55 loaves. After that, the bakery bakes another 57 loaves. Next, the bakery bakes another 37 loaves. On Friday, the bakery bakes another 23 loaves. After that, the bakery sells 9 loaves. Then, the amount in the bakery grows by 25 percent of what was there. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **420**

**2.** _account_

```
Q: Priya opens a savings account and deposits 126 dollars on the first day. A colleague mentioned that last year's record had been 79. After that, the account has 17 dollars withdrawn in cash. On Tuesday, the account receives a paycheck deposit of 21 dollars. A nearby shop was offering 17 percent off unrelated items. Next, the account is charged a fee of 51 dollars. On Wednesday, the account receives a refund of 16 dollars. After that, the account receives a paycheck deposit of 11 dollars. Shortly after, the account receives a paycheck deposit of 23 dollars. On Thursday, the account receives a paycheck deposit of 47 dollars. Later, the account pays out a bill of 39 dollars. After that, the account receives a refund of 8 dollars. Priya's phone battery was at 21 percent. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **145**

**3.** _bus_

```
Q: A city bus driven by Mateo leaves the depot with 240 passengers on board. The radio played 76 songs during the shift. Next, the bus picks up 11 passengers at the next stop. On Tuesday, the bus lets 55 passengers board at the station. Next, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. Next, the bus lets 40 passengers board at the station. On Wednesday, the bus picks up 13 passengers at the next stop. Later, the bus has 36 passengers get off at the market. Later, the bus has 35 passengers get off at the market. Mateo's phone battery was at 11 percent. Later, the bus lets 42 passengers board at the station. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **177**

**4.** _library_

```
Q: The school library managed by Ivan has 95 books on its shelves at the start of the term. Later, the library discards 60 damaged books. Shortly after, the library gets 40 newly purchased books. On Tuesday, the library gets 38 newly purchased books. Ivan's phone battery was at 15 percent. Shortly after, the library receives 43 donated books. Ivan had worked 21 shifts there that year. The radio played 62 songs during the shift. Later, the library discards 24 damaged books. On Thursday, the library lends out 54 books that are never returned. Later, the library lends out 6 books that are never returned. Then, the library gets 32 newly purchased books. On Friday, the library receives 55 donated books. After that, the library discards 7 damaged books. Next, the library receives 47 donated books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **199**

**5.** _tank_

```
Q: A water tank looked after by Goran holds 163 litres of water at sunrise. Next, the tank supplies 58 litres to the kitchen. Shortly after, the tank loses 22 litres to irrigation. On Tuesday, the tank is filled with 8 more litres from the well. Next, the tank loses 27 litres to irrigation. Later, the tank is filled with 10 more litres from the well. The weather that day was 23 degrees and cloudy. Shortly after, the tank collects 8 litres of rain. Next, the tank is filled with 13 more litres from the well. On Thursday, the tank is filled with 5 more litres from the well. Shortly after, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. Then, the tank is filled with 44 more litres from the well. On Friday, the tank loses 5 litres to irrigation. After that, the tank collects 20 litres of rain. Shortly after, the tank collects 17 litres of rain. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **126**

**6.** _warehouse_

```
Q: Dara manages a warehouse that holds 163 boxes at the beginning of the week. Next, the warehouse gets 43 boxes back from a returned order. A nearby shop was offering 17 percent off unrelated items. Dara had worked 82 shifts there that year. Next, the warehouse receives a truck with 35 boxes. After that, the warehouse gets 11 boxes back from a returned order. On Wednesday, the warehouse ships 50 boxes to customers. Next, the warehouse receives a truck with 51 boxes. Then, the warehouse ships 31 boxes to customers. On Thursday, the warehouse receives a truck with 41 boxes. Then, the warehouse gets 22 boxes back from a returned order. Next, the warehouse ships 18 boxes to customers. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **267**

**7.** _bakery_

```
Q: Nadia runs a small bakery and starts Monday morning with 127 loaves of bread on the shelves. A colleague mentioned that last year's record had been 74. After that, the bakery bakes another 15 loaves. On Tuesday, the bakery donates 29 loaves to a shelter. Shortly after, the bakery receives a delivery of 15 loaves from a partner bakery. Then, the bakery sells 23 loaves. On Wednesday, the bakery donates 7 loaves to a shelter. Later, the bakery sells 12 loaves. Then, the bakery receives a delivery of 23 loaves from a partner bakery. A colleague mentioned that last year's record had been 19. Then, the bakery throws away 10 stale loaves. A nearby shop was offering 28 percent off unrelated items. On Friday, the bakery receives a delivery of 59 loaves from a partner bakery. Next, the bakery receives a delivery of 13 loaves from a partner bakery. Shortly after, the bakery bakes another 39 loaves. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **210**

**8.** _account_

```
Q: Joy opens a savings account and deposits 44 dollars on the first day. Later, the account receives a paycheck deposit of 9 dollars. A nearby shop was offering 48 percent off unrelated items. On Tuesday, the account pays out a bill of 41 dollars. After that, the account receives a refund of 35 dollars. Shortly after, the account has 9 dollars withdrawn in cash. On Wednesday, the account pays out a bill of 28 dollars. Later, the account receives a paycheck deposit of 41 dollars. Then, the account receives a paycheck deposit of 39 dollars. On Thursday, the account receives a paycheck deposit of 38 dollars. The radio played 79 songs during the shift. Next, the account is charged a fee of 11 dollars. On Friday, the account receives a refund of 19 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **136**

**9.** _bus_

```
Q: A city bus driven by Fatima leaves the depot with 113 passengers on board. Fatima's phone battery was at 81 percent. Shortly after, the bus lets 49 passengers board at the station. On Tuesday, the bus picks up 29 passengers at the next stop. Next, the bus lets 47 passengers board at the station. Then, the bus lets 5 passengers board at the station. On Wednesday, the bus picks up 7 passengers at the next stop. Next, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. A nearby shop was offering 61 percent off unrelated items. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **125**

**10.** _library_

```
Q: The school library managed by Lena has 287 books on its shelves at the start of the term. Shortly after, the library receives 8 donated books. Later, the library receives 37 donated books. On Tuesday, the library discards 4 damaged books. Then, exactly half of the books in the library are taken out for an inspection and are never brought back. Later, the amount in the library grows by 25 percent of what was there. On Wednesday, the library lends out 44 books that are never returned. Next, the library discards 13 damaged books. After that, the library discards 31 damaged books. On Thursday, the library receives 13 donated books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **130**

**11.** _tank_

```
Q: A water tank looked after by Omar holds 223 litres of water at sunrise. After that, the tank collects 57 litres of rain. Then, the tank loses 27 litres to irrigation. On Tuesday, the tank collects 9 litres of rain. Next, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. Shortly after, the tank loses 16 litres to irrigation. On Wednesday, the tank loses 19 litres to irrigation. Next, the tank collects 50 litres of rain. Next, the tank loses 51 litres to irrigation. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **95**

**12.** _warehouse_

```
Q: Sven manages a warehouse that holds 199 boxes at the beginning of the week. Later, the warehouse sends 10 boxes to another branch. Later, the warehouse receives a truck with 19 boxes. On Tuesday, the amount in the warehouse grows by 25 percent of what was there. Next, the warehouse gets 43 boxes back from a returned order. A colleague mentioned that last year's record had been 18. On Wednesday, the warehouse ships 18 boxes to customers. Sven had worked 78 shifts there that year. After that, the warehouse sends 6 boxes to another branch. Sven's phone battery was at 35 percent. Then, the warehouse ships 31 boxes to customers. After that, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. On Friday, the warehouse ships 27 boxes to customers. Then, the warehouse receives a truck with 24 boxes. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **121**

**13.** _bakery_

```
Q: Omar runs a small bakery and starts Monday morning with 259 loaves of bread on the shelves. Then, the bakery bakes another 21 loaves. Shortly after, the bakery bakes another 54 loaves. On Tuesday, the bakery throws away 28 stale loaves. Later, the bakery donates 16 loaves to a shelter. Next, the bakery receives a delivery of 37 loaves from a partner bakery. On Wednesday, the bakery bakes another 5 loaves. After that, the bakery throws away 47 stale loaves. Then, the bakery receives a delivery of 6 loaves from a partner bakery. On Thursday, the bakery receives a delivery of 42 loaves from a partner bakery. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **333**

**14.** _account_

```
Q: Goran opens a savings account and deposits 140 dollars on the first day. After that, the account is charged a fee of 50 dollars. After that, the account receives a refund of 27 dollars. A nearby shop was offering 17 percent off unrelated items. Shortly after, the account receives a refund of 57 dollars. Later, the account pays out a bill of 10 dollars. Goran had worked 66 shifts there that year. After that, the account has 45 dollars withdrawn in cash. After that, the account pays out a bill of 21 dollars. On Thursday, the account pays out a bill of 44 dollars. Then, the account receives a refund of 31 dollars. After that, the account has 3 dollars withdrawn in cash. On Friday, the account receives a paycheck deposit of 25 dollars. Then, the account receives a refund of 12 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **119**

**15.** _bus_

```
Q: A city bus driven by Fatima leaves the depot with 217 passengers on board. Shortly after, the bus picks up 9 passengers at the next stop. Shortly after, the bus drops off 29 passengers. On Tuesday, the bus drops off 55 passengers. Shortly after, the bus has 5 passengers get off at the market. After that, the bus has 48 passengers get off at the market. A colleague mentioned that last year's record had been 58. After that, the bus picks up 35 passengers at the next stop. Next, the bus has 15 passengers get off at the market. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **109**

**16.** _library_

```
Q: The school library managed by Rosa has 298 books on its shelves at the start of the term. Later, the library discards 53 damaged books. Then, the library discards 39 damaged books. On Tuesday, the library gets 56 newly purchased books. After that, the library discards 21 damaged books. After that, the library receives 24 donated books. On Wednesday, the library lends out 21 books that are never returned. The radio played 18 songs during the shift. After that, the library gets 50 newly purchased books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **294**

**17.** _tank_

```
Q: A water tank looked after by Kofi holds 218 litres of water at sunrise. Later, the tank supplies 57 litres to the kitchen. Later, the tank loses 4 litres to irrigation. On Tuesday, the tank is filled with 38 more litres from the well. Then, the tank is filled with 13 more litres from the well. A nearby shop was offering 27 percent off unrelated items. On Wednesday, the tank is filled with 23 more litres from the well. Next, the tank is filled with 10 more litres from the well. Next, the tank supplies 43 litres to the kitchen. Kofi's phone battery was at 20 percent. Later, the tank loses 8 litres to irrigation. Next, the tank loses 10 litres to irrigation. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **180**

**18.** _warehouse_

```
Q: Fatima manages a warehouse that holds 139 boxes at the beginning of the week. Later, the warehouse ships 21 boxes to customers. After that, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. On Tuesday, the warehouse gets 22 boxes back from a returned order. After that, the warehouse sends 18 boxes to another branch. Then, the warehouse sends 31 boxes to another branch. On Wednesday, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. After that, the warehouse ships 7 boxes to customers. Shortly after, the warehouse receives a truck with 38 boxes. Fatima had worked 86 shifts there that year. Later, the warehouse ships 27 boxes to customers. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **20**

**19.** _bakery_

```
Q: Eli runs a small bakery and starts Monday morning with 252 loaves of bread on the shelves. After that, the bakery sells 36 loaves. Next, the bakery throws away 47 stale loaves. On Tuesday, the bakery throws away 18 stale loaves. Then, the bakery throws away 57 stale loaves. After that, the bakery bakes another 24 loaves. On Wednesday, the bakery throws away 10 stale loaves. After that, the bakery receives a delivery of 22 loaves from a partner bakery. Eli's phone battery was at 13 percent. On Thursday, the bakery receives a delivery of 8 loaves from a partner bakery. After that, exactly half of the loaves of bread in the bakery are taken out for an inspection and are never brought back. Then, the bakery bakes another 56 loaves. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **125**

**20.** _account_

```
Q: Rosa opens a savings account and deposits 63 dollars on the first day. Next, the account receives a refund of 41 dollars. Then, the account receives a refund of 53 dollars. On Tuesday, the account receives a paycheck deposit of 6 dollars. Shortly after, the account receives a refund of 35 dollars. Later, the account has 54 dollars withdrawn in cash. On Wednesday, the account is charged a fee of 30 dollars. Later, the account receives a paycheck deposit of 24 dollars. Rosa's phone battery was at 13 percent. On Thursday, the account has 46 dollars withdrawn in cash. A colleague mentioned that last year's record had been 70. Next, the amount in the account grows by 25 percent of what was there. On Friday, the account is charged a fee of 57 dollars. Later, the account receives a paycheck deposit of 40 dollars. Shortly after, the account receives a paycheck deposit of 24 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **122**

**21.** _bus_

```
Q: A city bus driven by Tariq leaves the depot with 212 passengers on board. Then, the bus has 43 passengers get off at the market. Later, the bus picks up 20 passengers at the next stop. On Tuesday, the bus lets 51 passengers board at the station. A colleague mentioned that last year's record had been 70. Later, the bus has 29 passengers get off at the market. On Wednesday, the bus has 32 passengers get off at the market. After that, the bus picks up 11 passengers at the next stop. After that, the bus picks up 46 passengers at the next stop. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **236**

**22.** _library_

```
Q: The school library managed by Joy has 262 books on its shelves at the start of the term. Next, exactly half of the books in the library are taken out for an inspection and are never brought back. Next, the library receives 14 donated books. On Tuesday, the library discards 16 damaged books. Next, the library gets 57 newly purchased books. Next, exactly half of the books in the library are taken out for an inspection and are never brought back. On Wednesday, the library lends out 53 books that are never returned. Then, exactly half of the books in the library are taken out for an inspection and are never brought back. Shortly after, the library receives 40 donated books. On Thursday, exactly half of the books in the library are taken out for an inspection and are never brought back. Shortly after, the library lends out 17 books that are never returned. Next, the library receives 34 donated books. On Friday, the library lends out 37 books that are never returned. After that, the library gets 8 newly purchased books. Shortly after, the library lends out 7 books that are never returned. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **11**

**23.** _tank_

```
Q: A water tank looked after by Sven holds 53 litres of water at sunrise. Sven had worked 8 shifts there that year. A colleague mentioned that last year's record had been 33. On Tuesday, the tank is filled with 12 more litres from the well. Sven's phone battery was at 3 percent. Next, the tank supplies 14 litres to the kitchen. On Wednesday, the tank supplies 28 litres to the kitchen. Next, the tank is filled with 54 more litres from the well. Shortly after, the tank collects 13 litres of rain. The radio played 24 songs during the shift. The radio played 27 songs during the shift. After that, the tank collects 17 litres of rain. Sven's phone battery was at 67 percent. After that, the tank is filled with 8 more litres from the well. Next, the tank is filled with 27 more litres from the well. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **142**

**24.** _warehouse_

```
Q: Ben manages a warehouse that holds 147 boxes at the beginning of the week. Shortly after, the warehouse sends 17 boxes to another branch. Next, the warehouse receives a truck with 40 boxes. The weather that day was 48 degrees and cloudy. Next, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. Later, the warehouse sends 39 boxes to another branch. The weather that day was 40 degrees and cloudy. Then, the warehouse gets 59 boxes back from a returned order. Shortly after, the warehouse sends 15 boxes to another branch. On Thursday, the warehouse receives a truck with 54 boxes. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **144**

**25.** _bakery_

```
Q: Quinn runs a small bakery and starts Monday morning with 171 loaves of bread on the shelves. Shortly after, the bakery throws away 30 stale loaves. Shortly after, the bakery bakes another 40 loaves. On Tuesday, the bakery bakes another 34 loaves. Later, the bakery bakes another 44 loaves. Then, the bakery throws away 40 stale loaves. A nearby shop was offering 63 percent off unrelated items. Then, the bakery receives a delivery of 33 loaves from a partner bakery. Later, the bakery receives a delivery of 48 loaves from a partner bakery. On Thursday, the bakery donates 54 loaves to a shelter. Shortly after, the bakery sells 9 loaves. Next, the bakery receives a delivery of 49 loaves from a partner bakery. On Friday, exactly half of the loaves of bread in the bakery are taken out for an inspection and are never brought back. Shortly after, the bakery bakes another 32 loaves. Shortly after, the bakery bakes another 38 loaves. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **213**

**26.** _account_

```
Q: Ben opens a savings account and deposits 250 dollars on the first day. Then, the account receives a refund of 23 dollars. Shortly after, the account is charged a fee of 18 dollars. On Tuesday, the account receives a refund of 11 dollars. Later, the account receives a paycheck deposit of 22 dollars. After that, the account pays out a bill of 11 dollars. On Wednesday, the account receives a refund of 58 dollars. After that, the account receives a refund of 13 dollars. Shortly after, the account receives a paycheck deposit of 45 dollars. On Thursday, the account is charged a fee of 18 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **375**

**27.** _bus_

```
Q: A city bus driven by Kofi leaves the depot with 145 passengers on board. Next, the bus lets 25 passengers board at the station. After that, the bus drops off 57 passengers. On Tuesday, the bus picks up 30 passengers at the next stop. Later, the bus picks up 12 passengers at the next stop. Then, the bus picks up 41 passengers at the next stop. On Wednesday, the bus has 35 passengers get off at the market. After that, the bus has 3 passengers get off at the market. Next, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. Kofi had worked 75 shifts there that year. After that, the bus lets 41 passengers board at the station. After that, the amount in the bus grows by 25 percent of what was there. On Friday, the bus lets 43 passengers board at the station. After that, the bus lets 43 passengers board at the station. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **236**

**28.** _library_

```
Q: The school library managed by Lena has 269 books on its shelves at the start of the term. Then, the library discards 55 damaged books. Shortly after, the library discards 46 damaged books. On Tuesday, the library gets 17 newly purchased books. The radio played 61 songs during the shift. Then, the library gets 5 newly purchased books. On Wednesday, the library receives 60 donated books. Shortly after, the library gets 9 newly purchased books. After that, the library receives 6 donated books. The weather that day was 61 degrees and cloudy. Later, the library discards 39 damaged books. The weather that day was 33 degrees and cloudy. On Friday, the library discards 3 damaged books. Next, the library receives 33 donated books. Then, the library receives 33 donated books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **289**

**29.** _tank_

```
Q: A water tank looked after by Ben holds 104 litres of water at sunrise. A nearby shop was offering 63 percent off unrelated items. Later, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. A nearby shop was offering 84 percent off unrelated items. A colleague mentioned that last year's record had been 4. After that, the tank collects 50 litres of rain. On Wednesday, the tank supplies 3 litres to the kitchen. The radio played 12 songs during the shift. Shortly after, the tank is filled with 41 more litres from the well. The radio played 24 songs during the shift. Next, the tank supplies 59 litres to the kitchen. Then, the tank is filled with 14 more litres from the well. On Friday, the tank collects 56 litres of rain. After that, the tank is filled with 28 more litres from the well. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **179**

**30.** _warehouse_

```
Q: Chen manages a warehouse that holds 111 boxes at the beginning of the week. Shortly after, the warehouse gets 24 boxes back from a returned order. Later, the warehouse gets 38 boxes back from a returned order. On Tuesday, the warehouse gets 15 boxes back from a returned order. After that, the warehouse receives a truck with 60 boxes. Later, the amount in the warehouse grows by 25 percent of what was there. On Wednesday, the warehouse sends 13 boxes to another branch. Next, the warehouse gets 32 boxes back from a returned order. After that, the warehouse gets 13 boxes back from a returned order. On Thursday, the warehouse sends 40 boxes to another branch. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **302**

**31.** _bakery_

```
Q: Joy runs a small bakery and starts Monday morning with 111 loaves of bread on the shelves. After that, the bakery bakes another 6 loaves. After that, the bakery throws away 47 stale loaves. On Tuesday, the bakery bakes another 57 loaves. Later, the bakery donates 25 loaves to a shelter. A nearby shop was offering 21 percent off unrelated items. On Wednesday, exactly half of the loaves of bread in the bakery are taken out for an inspection and are never brought back. Shortly after, the bakery sells 36 loaves. Then, the bakery sells 9 loaves. A nearby shop was offering 61 percent off unrelated items. Next, the bakery receives a delivery of 23 loaves from a partner bakery. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **29**

**32.** _account_

```
Q: Lena opens a savings account and deposits 276 dollars on the first day. Later, the amount in the account grows by 25 percent of what was there. Then, the account receives a refund of 50 dollars. On Tuesday, the account receives a refund of 10 dollars. Next, the account is charged a fee of 55 dollars. Next, the account pays out a bill of 6 dollars. On Wednesday, the account receives a paycheck deposit of 8 dollars. The radio played 72 songs during the shift. Then, exactly half of the dollars in the account are taken out for an inspection and are never brought back. On Thursday, the account is charged a fee of 29 dollars. Later, the account receives a refund of 51 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **198**

**33.** _bus_

```
Q: A city bus driven by Nadia leaves the depot with 260 passengers on board. Later, the bus has 3 passengers get off at the market. Next, the bus lets 56 passengers board at the station. On Tuesday, the bus lets 16 passengers board at the station. Later, the bus drops off 29 passengers. A colleague mentioned that last year's record had been 76. A nearby shop was offering 35 percent off unrelated items. Later, the bus picks up 56 passengers at the next stop. Next, the bus lets 52 passengers board at the station. A nearby shop was offering 60 percent off unrelated items. A nearby shop was offering 48 percent off unrelated items. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **408**

**34.** _library_

```
Q: The school library managed by Dara has 198 books on its shelves at the start of the term. Then, the library lends out 14 books that are never returned. Shortly after, the library lends out 33 books that are never returned. On Tuesday, the library receives 55 donated books. Later, the library discards 12 damaged books. Then, the library receives 33 donated books. A colleague mentioned that last year's record had been 67. A colleague mentioned that last year's record had been 73. Then, the library discards 21 damaged books. On Thursday, the library receives 45 donated books. Shortly after, the library lends out 12 books that are never returned. Later, the library gets 17 newly purchased books. On Friday, the library lends out 54 books that are never returned. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **202**

**35.** _tank_

```
Q: A water tank looked after by Mateo holds 88 litres of water at sunrise. Shortly after, the tank is filled with 43 more litres from the well. Shortly after, the tank is filled with 8 more litres from the well. On Tuesday, the tank collects 51 litres of rain. Then, the tank supplies 25 litres to the kitchen. Next, the tank collects 16 litres of rain. On Wednesday, the tank collects 47 litres of rain. Later, the tank is filled with 49 more litres from the well. Next, the tank is filled with 35 more litres from the well. A nearby shop was offering 85 percent off unrelated items. Next, the tank loses 37 litres to irrigation. Next, the tank supplies 47 litres to the kitchen. A nearby shop was offering 14 percent off unrelated items. The weather that day was 93 degrees and cloudy. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **228**

**36.** _warehouse_

```
Q: Hana manages a warehouse that holds 205 boxes at the beginning of the week. A nearby shop was offering 37 percent off unrelated items. Later, the warehouse ships 23 boxes to customers. On Tuesday, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. Shortly after, the warehouse ships 26 boxes to customers. After that, the warehouse gets 51 boxes back from a returned order. On Wednesday, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. A colleague mentioned that last year's record had been 79. After that, the warehouse receives a truck with 59 boxes. A nearby shop was offering 34 percent off unrelated items. Then, the warehouse gets 12 boxes back from a returned order. Next, the warehouse sends 17 boxes to another branch. A colleague mentioned that last year's record had been 34. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **112**

**37.** _bakery_

```
Q: Tariq runs a small bakery and starts Monday morning with 295 loaves of bread on the shelves. Next, the bakery receives a delivery of 8 loaves from a partner bakery. Shortly after, the bakery throws away 25 stale loaves. On Tuesday, the bakery sells 46 loaves. Shortly after, the bakery sells 41 loaves. The weather that day was 27 degrees and cloudy. On Wednesday, the bakery receives a delivery of 16 loaves from a partner bakery. After that, the bakery donates 11 loaves to a shelter. Later, the bakery bakes another 48 loaves. On Thursday, exactly half of the loaves of bread in the bakery are taken out for an inspection and are never brought back. After that, the bakery bakes another 12 loaves. After that, the bakery throws away 18 stale loaves. Tariq's phone battery was at 31 percent. A nearby shop was offering 14 percent off unrelated items. After that, the bakery receives a delivery of 57 loaves from a partner bakery. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **173**

**38.** _account_

```
Q: Hana opens a savings account and deposits 294 dollars on the first day. Next, the account is charged a fee of 59 dollars. Next, the account receives a paycheck deposit of 6 dollars. On Tuesday, the account receives a refund of 49 dollars. Shortly after, the account receives a refund of 26 dollars. Later, the account receives a refund of 10 dollars. On Wednesday, the account receives a refund of 6 dollars. After that, the account receives a paycheck deposit of 8 dollars. Next, exactly half of the dollars in the account are taken out for an inspection and are never brought back. The weather that day was 6 degrees and cloudy. Next, the account receives a refund of 38 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **208**

**39.** _bus_

```
Q: A city bus driven by Goran leaves the depot with 242 passengers on board. Goran had worked 45 shifts there that year. Next, the bus lets 31 passengers board at the station. Goran's phone battery was at 89 percent. After that, the bus picks up 47 passengers at the next stop. Next, the bus lets 28 passengers board at the station. On Wednesday, the bus lets 19 passengers board at the station. Shortly after, the bus lets 45 passengers board at the station. A colleague mentioned that last year's record had been 9. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **412**

**40.** _library_

```
Q: The school library managed by Nadia has 85 books on its shelves at the start of the term. Then, the library gets 10 newly purchased books. Then, the library discards 40 damaged books. On Tuesday, the library receives 53 donated books. Shortly after, the library receives 52 donated books. Shortly after, exactly half of the books in the library are taken out for an inspection and are never brought back. On Wednesday, the library gets 42 newly purchased books. The weather that day was 34 degrees and cloudy. Then, the library gets 52 newly purchased books. On Thursday, the library gets 34 newly purchased books. After that, the library lends out 21 books that are never returned. Next, the library discards 51 damaged books. On Friday, the library discards 30 damaged books. After that, the library discards 23 damaged books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **83**

**41.** _tank_

```
Q: A water tank looked after by Mateo holds 121 litres of water at sunrise. Later, the tank collects 45 litres of rain. Later, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. On Tuesday, the tank loses 34 litres to irrigation. After that, the tank loses 31 litres to irrigation. After that, the tank collects 5 litres of rain. On Wednesday, the tank is filled with 10 more litres from the well. Then, the tank is filled with 51 more litres from the well. Next, the tank supplies 40 litres to the kitchen. On Thursday, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **22**

**42.** _warehouse_

```
Q: Quinn manages a warehouse that holds 143 boxes at the beginning of the week. Next, the warehouse ships 57 boxes to customers. Then, the warehouse gets 43 boxes back from a returned order. Quinn's phone battery was at 66 percent. Then, the warehouse gets 40 boxes back from a returned order. Then, the warehouse receives a truck with 36 boxes. On Wednesday, the warehouse receives a truck with 42 boxes. Later, the warehouse receives a truck with 47 boxes. After that, the warehouse ships 38 boxes to customers. On Thursday, the warehouse ships 53 boxes to customers. Later, the warehouse sends 32 boxes to another branch. Later, the warehouse receives a truck with 20 boxes. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **191**

**43.** _bakery_

```
Q: Goran runs a small bakery and starts Monday morning with 234 loaves of bread on the shelves. Then, the bakery receives a delivery of 11 loaves from a partner bakery. Later, the bakery bakes another 15 loaves. On Tuesday, the bakery bakes another 29 loaves. After that, the bakery bakes another 31 loaves. Later, the amount in the bakery grows by 25 percent of what was there. On Wednesday, the bakery receives a delivery of 7 loaves from a partner bakery. Later, the bakery receives a delivery of 7 loaves from a partner bakery. Then, the bakery bakes another 24 loaves. On Thursday, the bakery throws away 11 stale loaves. Then, the bakery receives a delivery of 53 loaves from a partner bakery. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **480**

**44.** _account_

```
Q: Eli opens a savings account and deposits 144 dollars on the first day. Later, the account has 9 dollars withdrawn in cash. Shortly after, the account has 43 dollars withdrawn in cash. On Tuesday, the account pays out a bill of 51 dollars. Later, the account receives a paycheck deposit of 59 dollars. Then, exactly half of the dollars in the account are taken out for an inspection and are never brought back. On Wednesday, the account receives a refund of 33 dollars. Later, the account receives a paycheck deposit of 25 dollars. Shortly after, the account has 47 dollars withdrawn in cash. On Thursday, the account is charged a fee of 20 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **41**

**45.** _bus_

```
Q: A city bus driven by Mateo leaves the depot with 115 passengers on board. Mateo had worked 22 shifts there that year. After that, the bus drops off 57 passengers. On Tuesday, the bus picks up 14 passengers at the next stop. After that, the bus picks up 20 passengers at the next stop. Shortly after, the bus lets 44 passengers board at the station. On Wednesday, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. After that, the bus has 18 passengers get off at the market. After that, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. On Thursday, the bus picks up 14 passengers at the next stop. Later, the bus picks up 19 passengers at the next stop. Then, the bus lets 51 passengers board at the station. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **109**

**46.** _library_

```
Q: The school library managed by Nadia has 55 books on its shelves at the start of the term. After that, the library lends out 40 books that are never returned. After that, the library receives 39 donated books. On Tuesday, the library discards 16 damaged books. Shortly after, the library gets 37 newly purchased books. Then, the library gets 28 newly purchased books. The weather that day was 94 degrees and cloudy. Next, the library receives 53 donated books. Next, the library lends out 35 books that are never returned. The weather that day was 54 degrees and cloudy. The radio played 35 songs during the shift. Later, the library discards 60 damaged books. On Friday, the library gets 57 newly purchased books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **118**

**47.** _tank_

```
Q: A water tank looked after by Ivan holds 143 litres of water at sunrise. Next, the tank loses 31 litres to irrigation. Then, the tank collects 60 litres of rain. On Tuesday, the tank loses 16 litres to irrigation. Then, the tank collects 28 litres of rain. After that, the tank supplies 58 litres to the kitchen. On Wednesday, the tank is filled with 26 more litres from the well. Later, the tank collects 51 litres of rain. Shortly after, the tank is filled with 36 more litres from the well. On Thursday, the tank collects 17 litres of rain. After that, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. After that, the amount in the tank grows by 25 percent of what was there. On Friday, the tank collects 22 litres of rain. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **182**

**48.** _warehouse_

```
Q: Sven manages a warehouse that holds 81 boxes at the beginning of the week. Next, the warehouse receives a truck with 8 boxes. Then, the warehouse gets 6 boxes back from a returned order. On Tuesday, the warehouse receives a truck with 15 boxes. After that, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. A colleague mentioned that last year's record had been 72. The weather that day was 83 degrees and cloudy. Then, the warehouse receives a truck with 46 boxes. Shortly after, the warehouse ships 14 boxes to customers. On Thursday, the warehouse gets 11 boxes back from a returned order. Later, the warehouse sends 56 boxes to another branch. Later, the warehouse sends 19 boxes to another branch. On Friday, the warehouse gets 13 boxes back from a returned order. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **36**

**49.** _bakery_

```
Q: Ana runs a small bakery and starts Monday morning with 247 loaves of bread on the shelves. After that, the bakery bakes another 58 loaves. After that, the bakery receives a delivery of 42 loaves from a partner bakery. On Tuesday, the bakery receives a delivery of 40 loaves from a partner bakery. Shortly after, the bakery receives a delivery of 6 loaves from a partner bakery. Then, the bakery sells 60 loaves. On Wednesday, the bakery donates 53 loaves to a shelter. After that, exactly half of the loaves of bread in the bakery are taken out for an inspection and are never brought back. Ana had worked 90 shifts there that year. On Thursday, the bakery bakes another 31 loaves. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **171**

**50.** _account_

```
Q: Omar opens a savings account and deposits 116 dollars on the first day. After that, the account receives a paycheck deposit of 12 dollars. Omar had worked 94 shifts there that year. The weather that day was 21 degrees and cloudy. After that, the account receives a refund of 53 dollars. Shortly after, the account pays out a bill of 20 dollars. On Wednesday, the account receives a paycheck deposit of 34 dollars. Later, the account is charged a fee of 32 dollars. Then, the account receives a paycheck deposit of 55 dollars. On Thursday, the account receives a paycheck deposit of 41 dollars. Later, the account receives a refund of 22 dollars. After that, the account receives a refund of 9 dollars. On Friday, the account receives a refund of 26 dollars. Then, exactly half of the dollars in the account are taken out for an inspection and are never brought back. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **158**

**51.** _bus_

```
Q: A city bus driven by Ivan leaves the depot with 214 passengers on board. Later, the bus picks up 14 passengers at the next stop. Later, the bus has 27 passengers get off at the market. On Tuesday, the bus lets 59 passengers board at the station. Then, the bus picks up 41 passengers at the next stop. A colleague mentioned that last year's record had been 16. On Wednesday, the bus has 9 passengers get off at the market. Then, the bus drops off 14 passengers. A nearby shop was offering 72 percent off unrelated items. On Thursday, the bus picks up 57 passengers at the next stop. Then, the bus lets 56 passengers board at the station. After that, the bus has 27 passengers get off at the market. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **364**

**52.** _library_

```
Q: The school library managed by Ana has 75 books on its shelves at the start of the term. Next, the library receives 41 donated books. Then, the library gets 33 newly purchased books. On Tuesday, the library lends out 47 books that are never returned. Then, the library receives 7 donated books. Shortly after, the library receives 21 donated books. On Wednesday, the library lends out 10 books that are never returned. Next, the library lends out 47 books that are never returned. Next, the library gets 10 newly purchased books. On Thursday, the library receives 13 donated books. Then, the amount in the library grows by 25 percent of what was there. Later, exactly half of the books in the library are taken out for an inspection and are never brought back. The weather that day was 75 degrees and cloudy. Shortly after, exactly half of the books in the library are taken out for an inspection and are never brought back. After that, the library gets 35 newly purchased books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **65**

**53.** _tank_

```
Q: A water tank looked after by Sven holds 181 litres of water at sunrise. Next, the tank is filled with 33 more litres from the well. Shortly after, the tank is filled with 49 more litres from the well. Sven had worked 23 shifts there that year. After that, the tank loses 13 litres to irrigation. After that, the tank is filled with 47 more litres from the well. On Wednesday, the tank loses 45 litres to irrigation. After that, the tank collects 27 litres of rain. Sven had worked 85 shifts there that year. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **279**

**54.** _warehouse_

```
Q: Joy manages a warehouse that holds 200 boxes at the beginning of the week. After that, the warehouse receives a truck with 28 boxes. Later, the warehouse receives a truck with 37 boxes. On Tuesday, the warehouse sends 9 boxes to another branch. Shortly after, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. Later, the warehouse receives a truck with 36 boxes. On Wednesday, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. The weather that day was 86 degrees and cloudy. Then, exactly half of the boxes in the warehouse are taken out for an inspection and are never brought back. On Thursday, the warehouse receives a truck with 44 boxes. Shortly after, the warehouse gets 19 boxes back from a returned order. Next, the warehouse receives a truck with 59 boxes. On Friday, the warehouse sends 18 boxes to another branch. Next, the warehouse receives a truck with 5 boxes. Later, the warehouse gets 15 boxes back from a returned order. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **165**

**55.** _bakery_

```
Q: Fatima runs a small bakery and starts Monday morning with 84 loaves of bread on the shelves. Later, the bakery donates 36 loaves to a shelter. Then, the amount in the bakery grows by 25 percent of what was there. On Tuesday, the bakery throws away 28 stale loaves. Fatima had worked 63 shifts there that year. Shortly after, the amount in the bakery grows by 25 percent of what was there. On Wednesday, the bakery bakes another 26 loaves. Shortly after, the bakery receives a delivery of 24 loaves from a partner bakery. The radio played 92 songs during the shift. Fatima's phone battery was at 49 percent. After that, the bakery bakes another 36 loaves. Fatima's phone battery was at 67 percent. How many loaves of bread are in the bakery at the end?
A: Let's think step by step.
```
Expected: **126**

**56.** _account_

```
Q: Omar opens a savings account and deposits 178 dollars on the first day. Then, the account pays out a bill of 42 dollars. Next, the account pays out a bill of 46 dollars. On Tuesday, the account receives a paycheck deposit of 36 dollars. Shortly after, the account receives a refund of 27 dollars. Later, the account receives a refund of 33 dollars. On Wednesday, the account receives a paycheck deposit of 32 dollars. Shortly after, the account receives a refund of 43 dollars. The radio played 40 songs during the shift. On Thursday, the account is charged a fee of 5 dollars. Shortly after, the account receives a paycheck deposit of 17 dollars. Next, the account pays out a bill of 29 dollars. On Friday, the account has 46 dollars withdrawn in cash. Next, the account is charged a fee of 20 dollars. Then, the account pays out a bill of 41 dollars. How many dollars are in the account at the end?
A: Let's think step by step.
```
Expected: **137**

**57.** _bus_

```
Q: A city bus driven by Goran leaves the depot with 98 passengers on board. Then, the bus lets 11 passengers board at the station. Shortly after, the bus lets 39 passengers board at the station. On Tuesday, the bus picks up 6 passengers at the next stop. Shortly after, exactly half of the passengers in the bus are taken out for an inspection and are never brought back. Then, the bus lets 15 passengers board at the station. On Wednesday, the bus drops off 8 passengers. A nearby shop was offering 19 percent off unrelated items. Shortly after, the bus drops off 29 passengers. On Thursday, the bus picks up 37 passengers at the next stop. Later, the bus has 16 passengers get off at the market. Then, the bus drops off 4 passengers. On Friday, the bus picks up 29 passengers at the next stop. Later, the bus drops off 52 passengers. How many passengers are in the bus at the end?
A: Let's think step by step.
```
Expected: **49**

**58.** _library_

```
Q: The school library managed by Rosa has 241 books on its shelves at the start of the term. A colleague mentioned that last year's record had been 87. Later, the library discards 4 damaged books. Rosa had worked 76 shifts there that year. Next, the library lends out 30 books that are never returned. Later, the library gets 40 newly purchased books. On Wednesday, the library receives 18 donated books. Next, the library lends out 49 books that are never returned. Later, the library receives 50 donated books. How many books are in the library at the end?
A: Let's think step by step.
```
Expected: **266**

**59.** _tank_

```
Q: A water tank looked after by Rosa holds 275 litres of water at sunrise. Later, the tank is filled with 18 more litres from the well. After that, the tank loses 37 litres to irrigation. On Tuesday, exactly half of the litres of water in the tank are taken out for an inspection and are never brought back. Later, the amount in the tank grows by 25 percent of what was there. Shortly after, the tank collects 41 litres of rain. On Wednesday, the tank loses 55 litres to irrigation. After that, the tank supplies 7 litres to the kitchen. Shortly after, the tank collects 8 litres of rain. How many litres of water are in the tank at the end?
A: Let's think step by step.
```
Expected: **147**

**60.** _warehouse_

```
Q: Quinn manages a warehouse that holds 266 boxes at the beginning of the week. Then, the warehouse ships 32 boxes to customers. Shortly after, the warehouse gets 53 boxes back from a returned order. On Tuesday, the warehouse gets 42 boxes back from a returned order. Quinn's phone battery was at 26 percent. Later, the warehouse sends 43 boxes to another branch. On Wednesday, the warehouse gets 9 boxes back from a returned order. Shortly after, the warehouse gets 17 boxes back from a returned order. Shortly after, the warehouse sends 30 boxes to another branch. On Thursday, the warehouse receives a truck with 24 boxes. A nearby shop was offering 32 percent off unrelated items. Later, the warehouse ships 3 boxes to customers. On Friday, the warehouse receives a truck with 23 boxes. How many boxes are in the warehouse at the end?
A: Let's think step by step.
```
Expected: **326**

## Long-context shipping logs (60 prompts, about 1724 tokens on average)

**61.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-9936 was dispatched on day 15 of the month from the Nairobi warehouse. It contained 44 batteries for the Marketing department and was signed off by Tariq.
Shipment SH-1402 was dispatched on day 13 of the month from the Warsaw warehouse. It contained 19 relays for the Logistics department and was signed off by Sven.
Shipment SH-5271 was dispatched on day 6 of the month from the Lisbon warehouse. It contained 37 pumps for the Research department and was signed off by Fatima.
… (31 more log lines) …

Q: How many cables were in shipment SH-3856?
A:
```
Expected: **12**

**62.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7231 was dispatched on day 26 of the month from the Cairo warehouse. It contained 36 pumps for the Marketing department and was signed off by Nadia.
Shipment SH-9610 was dispatched on day 26 of the month from the Athens warehouse. It contained 1 pumps for the Finance department and was signed off by Ana.
Shipment SH-8522 was dispatched on day 23 of the month from the Havana warehouse. It contained 37 pumps for the Research department and was signed off by Quinn.
… (46 more log lines) …

Q: Who signed off shipment SH-2930?
A:
```
Expected: **Fatima**

**63.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5390 was dispatched on day 7 of the month from the Havana warehouse. It contained 28 relays for the Research department and was signed off by Omar.
Shipment SH-8895 was dispatched on day 27 of the month from the Warsaw warehouse. It contained 28 cables for the Security department and was signed off by Tariq.
Shipment SH-7412 was dispatched on day 13 of the month from the Dublin warehouse. It contained 18 relays for the Support department and was signed off by Goran.
… (44 more log lines) …

Q: How many shipments in the log were dispatched from the Cairo warehouse?
A:
```
Expected: **3**

**64.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5486 was dispatched on day 14 of the month from the Lisbon warehouse. It contained 7 relays for the Support department and was signed off by Eli.
Shipment SH-8911 was dispatched on day 26 of the month from the Quito warehouse. It contained 8 batteries for the Finance department and was signed off by Ivan.
Shipment SH-7585 was dispatched on day 27 of the month from the Dublin warehouse. It contained 56 pumps for the Security department and was signed off by Kofi.
… (35 more log lines) …

Q: What is the total number of valves shipped across all shipments in the log?
A:
```
Expected: **396**

**65.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5225 was dispatched on day 18 of the month from the Athens warehouse. It contained 30 pumps for the Research department and was signed off by Priya.
Shipment SH-2517 was dispatched on day 26 of the month from the Warsaw warehouse. It contained 38 filters for the Logistics department and was signed off by Kofi.
Shipment SH-4127 was dispatched on day 28 of the month from the Hanoi warehouse. It contained 57 cables for the Security department and was signed off by Omar.
… (36 more log lines) …

Q: How many batteries were in shipment SH-3102?
A:
```
Expected: **58**

**66.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6646 was dispatched on day 14 of the month from the Havana warehouse. It contained 51 valves for the Security department and was signed off by Dara.
Shipment SH-1968 was dispatched on day 19 of the month from the Santiago warehouse. It contained 38 filters for the Marketing department and was signed off by Omar.
Shipment SH-7484 was dispatched on day 27 of the month from the Athens warehouse. It contained 22 valves for the Finance department and was signed off by Quinn.
… (34 more log lines) …

Q: Who signed off shipment SH-7484?
A:
```
Expected: **Quinn**

**67.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-9955 was dispatched on day 17 of the month from the Athens warehouse. It contained 16 gaskets for the Support department and was signed off by Eli.
Shipment SH-5686 was dispatched on day 13 of the month from the Havana warehouse. It contained 31 cables for the Security department and was signed off by Fatima.
Shipment SH-6440 was dispatched on day 6 of the month from the Oslo warehouse. It contained 52 cables for the Logistics department and was signed off by Omar.
… (48 more log lines) …

Q: How many shipments in the log were dispatched from the Oslo warehouse?
A:
```
Expected: **3**

**68.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3654 was dispatched on day 28 of the month from the Dublin warehouse. It contained 25 cables for the Security department and was signed off by Nadia.
Shipment SH-1041 was dispatched on day 7 of the month from the Cairo warehouse. It contained 7 relays for the Research department and was signed off by Mateo.
Shipment SH-3388 was dispatched on day 9 of the month from the Athens warehouse. It contained 34 valves for the Research department and was signed off by Goran.
… (38 more log lines) …

Q: What is the total number of filters shipped across all shipments in the log?
A:
```
Expected: **68**

**69.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1284 was dispatched on day 10 of the month from the Quito warehouse. It contained 37 pumps for the Security department and was signed off by Priya.
Shipment SH-8444 was dispatched on day 7 of the month from the Athens warehouse. It contained 13 filters for the Research department and was signed off by Mateo.
Shipment SH-9839 was dispatched on day 18 of the month from the Athens warehouse. It contained 6 pumps for the Support department and was signed off by Ana.
… (37 more log lines) …

Q: How many relays were in shipment SH-1575?
A:
```
Expected: **14**

**70.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1889 was dispatched on day 15 of the month from the Havana warehouse. It contained 45 gaskets for the Logistics department and was signed off by Goran.
Shipment SH-3469 was dispatched on day 14 of the month from the Madrid warehouse. It contained 40 filters for the Support department and was signed off by Ana.
Shipment SH-6628 was dispatched on day 18 of the month from the Hanoi warehouse. It contained 53 batteries for the Research department and was signed off by Quinn.
… (29 more log lines) …

Q: Who signed off shipment SH-7474?
A:
```
Expected: **Goran**

**71.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3987 was dispatched on day 27 of the month from the Cairo warehouse. It contained 48 valves for the Security department and was signed off by Goran.
Shipment SH-4853 was dispatched on day 15 of the month from the Dublin warehouse. It contained 11 sensors for the Finance department and was signed off by Rosa.
Shipment SH-2210 was dispatched on day 26 of the month from the Lima warehouse. It contained 39 cables for the Support department and was signed off by Fatima.
… (39 more log lines) …

Q: How many shipments in the log were dispatched from the Santiago warehouse?
A:
```
Expected: **3**

**72.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7495 was dispatched on day 23 of the month from the Madrid warehouse. It contained 8 pumps for the Research department and was signed off by Goran.
Shipment SH-8920 was dispatched on day 2 of the month from the Lisbon warehouse. It contained 25 filters for the Marketing department and was signed off by Nadia.
Shipment SH-8225 was dispatched on day 6 of the month from the Oslo warehouse. It contained 50 batteries for the Finance department and was signed off by Tariq.
… (37 more log lines) …

Q: What is the total number of gaskets shipped across all shipments in the log?
A:
```
Expected: **200**

**73.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1485 was dispatched on day 16 of the month from the Athens warehouse. It contained 44 gaskets for the Support department and was signed off by Chen.
Shipment SH-7217 was dispatched on day 19 of the month from the Lisbon warehouse. It contained 39 pumps for the Marketing department and was signed off by Lena.
Shipment SH-3251 was dispatched on day 28 of the month from the Cairo warehouse. It contained 12 gaskets for the Marketing department and was signed off by Dara.
… (48 more log lines) …

Q: How many batteries were in shipment SH-7895?
A:
```
Expected: **8**

**74.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7681 was dispatched on day 2 of the month from the Hanoi warehouse. It contained 25 gaskets for the Support department and was signed off by Dara.
Shipment SH-9511 was dispatched on day 12 of the month from the Lima warehouse. It contained 28 pumps for the Logistics department and was signed off by Goran.
Shipment SH-8717 was dispatched on day 21 of the month from the Dublin warehouse. It contained 13 valves for the Logistics department and was signed off by Ivan.
… (37 more log lines) …

Q: Who signed off shipment SH-6424?
A:
```
Expected: **Dara**

**75.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2334 was dispatched on day 17 of the month from the Lima warehouse. It contained 23 gaskets for the Research department and was signed off by Eli.
Shipment SH-3432 was dispatched on day 9 of the month from the Dublin warehouse. It contained 35 filters for the Finance department and was signed off by Priya.
Shipment SH-7963 was dispatched on day 12 of the month from the Havana warehouse. It contained 6 sensors for the Finance department and was signed off by Dara.
… (31 more log lines) …

Q: How many shipments in the log were dispatched from the Lima warehouse?
A:
```
Expected: **5**

**76.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5473 was dispatched on day 9 of the month from the Hanoi warehouse. It contained 23 gaskets for the Finance department and was signed off by Ivan.
Shipment SH-8496 was dispatched on day 20 of the month from the Riga warehouse. It contained 53 gaskets for the Security department and was signed off by Ivan.
Shipment SH-2315 was dispatched on day 4 of the month from the Hanoi warehouse. It contained 47 gaskets for the Security department and was signed off by Ben.
… (28 more log lines) …

Q: What is the total number of pumps shipped across all shipments in the log?
A:
```
Expected: **158**

**77.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6032 was dispatched on day 13 of the month from the Hanoi warehouse. It contained 43 batteries for the Marketing department and was signed off by Nadia.
Shipment SH-7850 was dispatched on day 5 of the month from the Nairobi warehouse. It contained 5 pumps for the Research department and was signed off by Sven.
Shipment SH-1968 was dispatched on day 15 of the month from the Lisbon warehouse. It contained 12 valves for the Logistics department and was signed off by Sven.
… (39 more log lines) …

Q: How many batteries were in shipment SH-8279?
A:
```
Expected: **34**

**78.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6670 was dispatched on day 1 of the month from the Dublin warehouse. It contained 32 gaskets for the Security department and was signed off by Rosa.
Shipment SH-9336 was dispatched on day 28 of the month from the Athens warehouse. It contained 58 pumps for the Marketing department and was signed off by Omar.
Shipment SH-8795 was dispatched on day 27 of the month from the Athens warehouse. It contained 40 valves for the Research department and was signed off by Goran.
… (39 more log lines) …

Q: Who signed off shipment SH-7399?
A:
```
Expected: **Omar**

**79.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1116 was dispatched on day 24 of the month from the Dublin warehouse. It contained 1 filters for the Logistics department and was signed off by Eli.
Shipment SH-3069 was dispatched on day 27 of the month from the Lisbon warehouse. It contained 38 pumps for the Finance department and was signed off by Rosa.
Shipment SH-4940 was dispatched on day 16 of the month from the Nairobi warehouse. It contained 31 cables for the Marketing department and was signed off by Ivan.
… (47 more log lines) …

Q: How many shipments in the log were dispatched from the Madrid warehouse?
A:
```
Expected: **7**

**80.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3603 was dispatched on day 21 of the month from the Warsaw warehouse. It contained 59 valves for the Marketing department and was signed off by Kofi.
Shipment SH-7944 was dispatched on day 22 of the month from the Bangkok warehouse. It contained 31 sensors for the Marketing department and was signed off by Sven.
Shipment SH-7602 was dispatched on day 1 of the month from the Cairo warehouse. It contained 3 sensors for the Marketing department and was signed off by Priya.
… (38 more log lines) …

Q: What is the total number of sensors shipped across all shipments in the log?
A:
```
Expected: **291**

**81.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5745 was dispatched on day 8 of the month from the Cairo warehouse. It contained 6 sensors for the Security department and was signed off by Omar.
Shipment SH-9436 was dispatched on day 20 of the month from the Lima warehouse. It contained 21 relays for the Marketing department and was signed off by Goran.
Shipment SH-1938 was dispatched on day 7 of the month from the Riga warehouse. It contained 1 batteries for the Logistics department and was signed off by Chen.
… (42 more log lines) …

Q: How many relays were in shipment SH-2681?
A:
```
Expected: **24**

**82.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3003 was dispatched on day 5 of the month from the Santiago warehouse. It contained 59 relays for the Finance department and was signed off by Chen.
Shipment SH-5316 was dispatched on day 1 of the month from the Quito warehouse. It contained 45 cables for the Research department and was signed off by Kofi.
Shipment SH-7874 was dispatched on day 11 of the month from the Nairobi warehouse. It contained 47 pumps for the Finance department and was signed off by Goran.
… (40 more log lines) …

Q: Who signed off shipment SH-4623?
A:
```
Expected: **Fatima**

**83.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-8535 was dispatched on day 7 of the month from the Madrid warehouse. It contained 23 relays for the Research department and was signed off by Eli.
Shipment SH-6733 was dispatched on day 17 of the month from the Riga warehouse. It contained 55 gaskets for the Support department and was signed off by Ana.
Shipment SH-2019 was dispatched on day 7 of the month from the Kyoto warehouse. It contained 7 valves for the Logistics department and was signed off by Ana.
… (26 more log lines) …

Q: How many shipments in the log were dispatched from the Havana warehouse?
A:
```
Expected: **1**

**84.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7292 was dispatched on day 10 of the month from the Madrid warehouse. It contained 15 pumps for the Marketing department and was signed off by Eli.
Shipment SH-6892 was dispatched on day 27 of the month from the Cairo warehouse. It contained 31 filters for the Research department and was signed off by Sven.
Shipment SH-1135 was dispatched on day 8 of the month from the Warsaw warehouse. It contained 19 sensors for the Support department and was signed off by Sven.
… (39 more log lines) …

Q: What is the total number of filters shipped across all shipments in the log?
A:
```
Expected: **82**

**85.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-9147 was dispatched on day 27 of the month from the Hanoi warehouse. It contained 3 pumps for the Marketing department and was signed off by Hana.
Shipment SH-7613 was dispatched on day 13 of the month from the Madrid warehouse. It contained 31 sensors for the Finance department and was signed off by Rosa.
Shipment SH-6565 was dispatched on day 15 of the month from the Riga warehouse. It contained 10 filters for the Security department and was signed off by Mateo.
… (46 more log lines) …

Q: How many relays were in shipment SH-8712?
A:
```
Expected: **14**

**86.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6375 was dispatched on day 2 of the month from the Lisbon warehouse. It contained 28 gaskets for the Marketing department and was signed off by Ana.
Shipment SH-7926 was dispatched on day 26 of the month from the Oslo warehouse. It contained 59 pumps for the Marketing department and was signed off by Ana.
Shipment SH-9713 was dispatched on day 1 of the month from the Nairobi warehouse. It contained 17 pumps for the Support department and was signed off by Hana.
… (36 more log lines) …

Q: Who signed off shipment SH-7689?
A:
```
Expected: **Fatima**

**87.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2056 was dispatched on day 15 of the month from the Warsaw warehouse. It contained 22 relays for the Support department and was signed off by Rosa.
Shipment SH-1188 was dispatched on day 18 of the month from the Warsaw warehouse. It contained 60 cables for the Marketing department and was signed off by Joy.
Shipment SH-7163 was dispatched on day 16 of the month from the Santiago warehouse. It contained 28 filters for the Research department and was signed off by Rosa.
… (39 more log lines) …

Q: How many shipments in the log were dispatched from the Warsaw warehouse?
A:
```
Expected: **3**

**88.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5025 was dispatched on day 17 of the month from the Athens warehouse. It contained 42 pumps for the Security department and was signed off by Ben.
Shipment SH-3438 was dispatched on day 13 of the month from the Dublin warehouse. It contained 9 relays for the Security department and was signed off by Omar.
Shipment SH-6578 was dispatched on day 27 of the month from the Warsaw warehouse. It contained 23 batteries for the Research department and was signed off by Quinn.
… (44 more log lines) …

Q: What is the total number of cables shipped across all shipments in the log?
A:
```
Expected: **138**

**89.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1498 was dispatched on day 7 of the month from the Hanoi warehouse. It contained 28 pumps for the Finance department and was signed off by Chen.
Shipment SH-9644 was dispatched on day 2 of the month from the Lisbon warehouse. It contained 19 pumps for the Security department and was signed off by Mateo.
Shipment SH-6727 was dispatched on day 28 of the month from the Madrid warehouse. It contained 35 filters for the Marketing department and was signed off by Priya.
… (49 more log lines) …

Q: How many filters were in shipment SH-8628?
A:
```
Expected: **40**

**90.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4666 was dispatched on day 5 of the month from the Nairobi warehouse. It contained 26 pumps for the Research department and was signed off by Sven.
Shipment SH-7519 was dispatched on day 22 of the month from the Hanoi warehouse. It contained 31 relays for the Support department and was signed off by Joy.
Shipment SH-4230 was dispatched on day 24 of the month from the Madrid warehouse. It contained 53 gaskets for the Marketing department and was signed off by Ivan.
… (33 more log lines) …

Q: Who signed off shipment SH-8673?
A:
```
Expected: **Tariq**

**91.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1072 was dispatched on day 20 of the month from the Santiago warehouse. It contained 50 filters for the Security department and was signed off by Goran.
Shipment SH-3316 was dispatched on day 14 of the month from the Hanoi warehouse. It contained 24 cables for the Marketing department and was signed off by Dara.
Shipment SH-9507 was dispatched on day 20 of the month from the Warsaw warehouse. It contained 21 filters for the Finance department and was signed off by Nadia.
… (47 more log lines) …

Q: How many shipments in the log were dispatched from the Riga warehouse?
A:
```
Expected: **4**

**92.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2182 was dispatched on day 13 of the month from the Nairobi warehouse. It contained 41 sensors for the Research department and was signed off by Ana.
Shipment SH-4565 was dispatched on day 15 of the month from the Oslo warehouse. It contained 30 cables for the Finance department and was signed off by Rosa.
Shipment SH-2234 was dispatched on day 4 of the month from the Hanoi warehouse. It contained 24 valves for the Logistics department and was signed off by Ana.
… (41 more log lines) …

Q: What is the total number of cables shipped across all shipments in the log?
A:
```
Expected: **146**

**93.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5957 was dispatched on day 2 of the month from the Lima warehouse. It contained 29 batteries for the Finance department and was signed off by Hana.
Shipment SH-2989 was dispatched on day 28 of the month from the Cairo warehouse. It contained 21 cables for the Marketing department and was signed off by Eli.
Shipment SH-4098 was dispatched on day 2 of the month from the Lisbon warehouse. It contained 51 filters for the Research department and was signed off by Mateo.
… (43 more log lines) …

Q: How many valves were in shipment SH-7261?
A:
```
Expected: **32**

**94.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6358 was dispatched on day 21 of the month from the Dublin warehouse. It contained 42 relays for the Marketing department and was signed off by Ivan.
Shipment SH-2702 was dispatched on day 22 of the month from the Kyoto warehouse. It contained 8 batteries for the Security department and was signed off by Mateo.
Shipment SH-9326 was dispatched on day 23 of the month from the Warsaw warehouse. It contained 59 cables for the Support department and was signed off by Nadia.
… (36 more log lines) …

Q: Who signed off shipment SH-9725?
A:
```
Expected: **Ana**

**95.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-1906 was dispatched on day 8 of the month from the Warsaw warehouse. It contained 27 pumps for the Logistics department and was signed off by Omar.
Shipment SH-8946 was dispatched on day 19 of the month from the Cairo warehouse. It contained 57 filters for the Logistics department and was signed off by Ana.
Shipment SH-4168 was dispatched on day 8 of the month from the Quito warehouse. It contained 39 batteries for the Marketing department and was signed off by Priya.
… (25 more log lines) …

Q: How many shipments in the log were dispatched from the Bangkok warehouse?
A:
```
Expected: **2**

**96.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-8804 was dispatched on day 11 of the month from the Athens warehouse. It contained 15 batteries for the Research department and was signed off by Lena.
Shipment SH-8381 was dispatched on day 21 of the month from the Dublin warehouse. It contained 24 pumps for the Logistics department and was signed off by Mateo.
Shipment SH-9957 was dispatched on day 16 of the month from the Nairobi warehouse. It contained 57 sensors for the Research department and was signed off by Chen.
… (38 more log lines) …

Q: What is the total number of batteries shipped across all shipments in the log?
A:
```
Expected: **210**

**97.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3434 was dispatched on day 9 of the month from the Riga warehouse. It contained 37 pumps for the Finance department and was signed off by Ana.
Shipment SH-8334 was dispatched on day 27 of the month from the Madrid warehouse. It contained 48 batteries for the Security department and was signed off by Quinn.
Shipment SH-9220 was dispatched on day 10 of the month from the Quito warehouse. It contained 10 cables for the Logistics department and was signed off by Dara.
… (46 more log lines) …

Q: How many sensors were in shipment SH-2848?
A:
```
Expected: **16**

**98.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7705 was dispatched on day 18 of the month from the Quito warehouse. It contained 14 pumps for the Security department and was signed off by Hana.
Shipment SH-7287 was dispatched on day 7 of the month from the Warsaw warehouse. It contained 36 sensors for the Marketing department and was signed off by Mateo.
Shipment SH-4362 was dispatched on day 3 of the month from the Dublin warehouse. It contained 58 gaskets for the Research department and was signed off by Omar.
… (45 more log lines) …

Q: Who signed off shipment SH-1583?
A:
```
Expected: **Nadia**

**99.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5796 was dispatched on day 22 of the month from the Riga warehouse. It contained 52 filters for the Logistics department and was signed off by Fatima.
Shipment SH-9710 was dispatched on day 18 of the month from the Lima warehouse. It contained 33 gaskets for the Security department and was signed off by Tariq.
Shipment SH-3154 was dispatched on day 11 of the month from the Warsaw warehouse. It contained 5 pumps for the Logistics department and was signed off by Eli.
… (38 more log lines) …

Q: How many shipments in the log were dispatched from the Nairobi warehouse?
A:
```
Expected: **2**

**100.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2918 was dispatched on day 1 of the month from the Havana warehouse. It contained 35 pumps for the Security department and was signed off by Rosa.
Shipment SH-9811 was dispatched on day 17 of the month from the Dublin warehouse. It contained 7 relays for the Finance department and was signed off by Lena.
Shipment SH-9216 was dispatched on day 7 of the month from the Nairobi warehouse. It contained 27 pumps for the Support department and was signed off by Fatima.
… (30 more log lines) …

Q: What is the total number of filters shipped across all shipments in the log?
A:
```
Expected: **65**

**101.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-7883 was dispatched on day 15 of the month from the Kyoto warehouse. It contained 60 cables for the Marketing department and was signed off by Dara.
Shipment SH-7701 was dispatched on day 14 of the month from the Athens warehouse. It contained 17 pumps for the Marketing department and was signed off by Lena.
Shipment SH-5173 was dispatched on day 15 of the month from the Oslo warehouse. It contained 53 sensors for the Finance department and was signed off by Quinn.
… (46 more log lines) …

Q: How many relays were in shipment SH-2367?
A:
```
Expected: **43**

**102.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-8144 was dispatched on day 22 of the month from the Hanoi warehouse. It contained 59 sensors for the Finance department and was signed off by Eli.
Shipment SH-4012 was dispatched on day 5 of the month from the Quito warehouse. It contained 35 batteries for the Research department and was signed off by Fatima.
Shipment SH-7657 was dispatched on day 21 of the month from the Lima warehouse. It contained 21 batteries for the Logistics department and was signed off by Fatima.
… (29 more log lines) …

Q: Who signed off shipment SH-2298?
A:
```
Expected: **Chen**

**103.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3738 was dispatched on day 11 of the month from the Lisbon warehouse. It contained 48 cables for the Logistics department and was signed off by Priya.
Shipment SH-3784 was dispatched on day 21 of the month from the Havana warehouse. It contained 53 valves for the Research department and was signed off by Omar.
Shipment SH-6371 was dispatched on day 1 of the month from the Oslo warehouse. It contained 1 batteries for the Security department and was signed off by Joy.
… (42 more log lines) …

Q: How many shipments in the log were dispatched from the Riga warehouse?
A:
```
Expected: **2**

**104.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-9568 was dispatched on day 11 of the month from the Lisbon warehouse. It contained 18 filters for the Security department and was signed off by Ben.
Shipment SH-8320 was dispatched on day 9 of the month from the Lima warehouse. It contained 14 valves for the Logistics department and was signed off by Chen.
Shipment SH-7691 was dispatched on day 16 of the month from the Athens warehouse. It contained 6 filters for the Logistics department and was signed off by Omar.
… (37 more log lines) …

Q: What is the total number of pumps shipped across all shipments in the log?
A:
```
Expected: **254**

**105.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4861 was dispatched on day 20 of the month from the Riga warehouse. It contained 8 batteries for the Research department and was signed off by Kofi.
Shipment SH-4492 was dispatched on day 6 of the month from the Santiago warehouse. It contained 38 batteries for the Support department and was signed off by Hana.
Shipment SH-6399 was dispatched on day 16 of the month from the Warsaw warehouse. It contained 56 gaskets for the Research department and was signed off by Quinn.
… (42 more log lines) …

Q: How many pumps were in shipment SH-4254?
A:
```
Expected: **38**

**106.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2560 was dispatched on day 23 of the month from the Madrid warehouse. It contained 32 gaskets for the Security department and was signed off by Chen.
Shipment SH-9771 was dispatched on day 18 of the month from the Dublin warehouse. It contained 40 relays for the Finance department and was signed off by Mateo.
Shipment SH-2643 was dispatched on day 27 of the month from the Madrid warehouse. It contained 54 sensors for the Marketing department and was signed off by Priya.
… (33 more log lines) …

Q: Who signed off shipment SH-2367?
A:
```
Expected: **Ben**

**107.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5946 was dispatched on day 23 of the month from the Lisbon warehouse. It contained 9 pumps for the Support department and was signed off by Fatima.
Shipment SH-1617 was dispatched on day 21 of the month from the Dublin warehouse. It contained 25 pumps for the Support department and was signed off by Fatima.
Shipment SH-6318 was dispatched on day 27 of the month from the Bangkok warehouse. It contained 47 cables for the Security department and was signed off by Omar.
… (40 more log lines) …

Q: How many shipments in the log were dispatched from the Madrid warehouse?
A:
```
Expected: **1**

**108.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4774 was dispatched on day 25 of the month from the Cairo warehouse. It contained 52 pumps for the Support department and was signed off by Eli.
Shipment SH-1235 was dispatched on day 6 of the month from the Santiago warehouse. It contained 27 gaskets for the Security department and was signed off by Joy.
Shipment SH-5018 was dispatched on day 4 of the month from the Madrid warehouse. It contained 20 pumps for the Marketing department and was signed off by Sven.
… (43 more log lines) …

Q: What is the total number of gaskets shipped across all shipments in the log?
A:
```
Expected: **171**

**109.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-8968 was dispatched on day 20 of the month from the Hanoi warehouse. It contained 58 valves for the Finance department and was signed off by Nadia.
Shipment SH-3062 was dispatched on day 22 of the month from the Havana warehouse. It contained 17 sensors for the Support department and was signed off by Kofi.
Shipment SH-3573 was dispatched on day 23 of the month from the Hanoi warehouse. It contained 6 batteries for the Marketing department and was signed off by Ben.
… (33 more log lines) …

Q: How many pumps were in shipment SH-7280?
A:
```
Expected: **24**

**110.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4481 was dispatched on day 19 of the month from the Dublin warehouse. It contained 1 valves for the Marketing department and was signed off by Tariq.
Shipment SH-9649 was dispatched on day 16 of the month from the Hanoi warehouse. It contained 38 gaskets for the Logistics department and was signed off by Sven.
Shipment SH-5838 was dispatched on day 27 of the month from the Santiago warehouse. It contained 50 relays for the Marketing department and was signed off by Quinn.
… (40 more log lines) …

Q: Who signed off shipment SH-9196?
A:
```
Expected: **Lena**

**111.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6276 was dispatched on day 7 of the month from the Athens warehouse. It contained 51 sensors for the Marketing department and was signed off by Sven.
Shipment SH-4560 was dispatched on day 20 of the month from the Lima warehouse. It contained 22 relays for the Logistics department and was signed off by Hana.
Shipment SH-9578 was dispatched on day 21 of the month from the Nairobi warehouse. It contained 40 valves for the Security department and was signed off by Priya.
… (47 more log lines) …

Q: How many shipments in the log were dispatched from the Warsaw warehouse?
A:
```
Expected: **5**

**112.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2646 was dispatched on day 9 of the month from the Lisbon warehouse. It contained 31 batteries for the Support department and was signed off by Ana.
Shipment SH-1882 was dispatched on day 3 of the month from the Havana warehouse. It contained 54 batteries for the Security department and was signed off by Fatima.
Shipment SH-4213 was dispatched on day 11 of the month from the Lisbon warehouse. It contained 27 pumps for the Logistics department and was signed off by Quinn.
… (33 more log lines) …

Q: What is the total number of relays shipped across all shipments in the log?
A:
```
Expected: **228**

**113.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-2914 was dispatched on day 2 of the month from the Lima warehouse. It contained 2 cables for the Logistics department and was signed off by Omar.
Shipment SH-8323 was dispatched on day 15 of the month from the Lima warehouse. It contained 29 gaskets for the Marketing department and was signed off by Ana.
Shipment SH-6068 was dispatched on day 1 of the month from the Cairo warehouse. It contained 17 relays for the Research department and was signed off by Nadia.
… (46 more log lines) …

Q: How many filters were in shipment SH-2151?
A:
```
Expected: **30**

**114.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3634 was dispatched on day 4 of the month from the Dublin warehouse. It contained 32 valves for the Support department and was signed off by Dara.
Shipment SH-8859 was dispatched on day 8 of the month from the Quito warehouse. It contained 12 valves for the Security department and was signed off by Mateo.
Shipment SH-2416 was dispatched on day 8 of the month from the Nairobi warehouse. It contained 39 sensors for the Support department and was signed off by Tariq.
… (44 more log lines) …

Q: Who signed off shipment SH-3467?
A:
```
Expected: **Lena**

**115.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-5236 was dispatched on day 2 of the month from the Riga warehouse. It contained 6 filters for the Security department and was signed off by Joy.
Shipment SH-9963 was dispatched on day 13 of the month from the Lima warehouse. It contained 33 valves for the Research department and was signed off by Joy.
Shipment SH-1383 was dispatched on day 5 of the month from the Riga warehouse. It contained 55 filters for the Finance department and was signed off by Ben.
… (31 more log lines) …

Q: How many shipments in the log were dispatched from the Nairobi warehouse?
A:
```
Expected: **3**

**116.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4338 was dispatched on day 14 of the month from the Kyoto warehouse. It contained 50 pumps for the Marketing department and was signed off by Sven.
Shipment SH-6392 was dispatched on day 16 of the month from the Madrid warehouse. It contained 31 gaskets for the Finance department and was signed off by Chen.
Shipment SH-2580 was dispatched on day 23 of the month from the Hanoi warehouse. It contained 37 batteries for the Research department and was signed off by Ivan.
… (46 more log lines) …

Q: What is the total number of pumps shipped across all shipments in the log?
A:
```
Expected: **438**

**117.** _lookup_qty_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3743 was dispatched on day 17 of the month from the Athens warehouse. It contained 24 filters for the Security department and was signed off by Nadia.
Shipment SH-6236 was dispatched on day 16 of the month from the Lima warehouse. It contained 45 valves for the Logistics department and was signed off by Quinn.
Shipment SH-7458 was dispatched on day 23 of the month from the Nairobi warehouse. It contained 31 filters for the Finance department and was signed off by Kofi.
… (26 more log lines) …

Q: How many cables were in shipment SH-2719?
A:
```
Expected: **6**

**118.** _lookup_clerk_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-3084 was dispatched on day 16 of the month from the Dublin warehouse. It contained 7 gaskets for the Finance department and was signed off by Tariq.
Shipment SH-7755 was dispatched on day 16 of the month from the Athens warehouse. It contained 32 cables for the Support department and was signed off by Fatima.
Shipment SH-9610 was dispatched on day 7 of the month from the Madrid warehouse. It contained 50 filters for the Logistics department and was signed off by Rosa.
… (46 more log lines) …

Q: Who signed off shipment SH-3849?
A:
```
Expected: **Ivan**

**119.** _count_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-4023 was dispatched on day 11 of the month from the Havana warehouse. It contained 44 gaskets for the Security department and was signed off by Quinn.
Shipment SH-9662 was dispatched on day 7 of the month from the Warsaw warehouse. It contained 35 valves for the Security department and was signed off by Kofi.
Shipment SH-2375 was dispatched on day 25 of the month from the Santiago warehouse. It contained 7 filters for the Security department and was signed off by Lena.
… (45 more log lines) …

Q: How many shipments in the log were dispatched from the Oslo warehouse?
A:
```
Expected: **3**

**120.** _sum_

```
The following is the monthly shipping log of a parts distributor. Read it carefully and answer the question at the end.

Shipment SH-6439 was dispatched on day 14 of the month from the Bangkok warehouse. It contained 18 gaskets for the Logistics department and was signed off by Kofi.
Shipment SH-3773 was dispatched on day 13 of the month from the Madrid warehouse. It contained 35 valves for the Marketing department and was signed off by Lena.
Shipment SH-2305 was dispatched on day 15 of the month from the Nairobi warehouse. It contained 42 pumps for the Finance department and was signed off by Hana.
… (28 more log lines) …

Q: What is the total number of valves shipped across all shipments in the log?
A:
```
Expected: **53**

## Python code tracing (60 prompts, about 132 tokens on average)

**121.** _chain540_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 5 + c for c in range(5)] for r in range(5)]
diag = sum(grid[i][i] for i in range(min(5, 5)))
r1 = diag * 2 + grid[-1][-1]

n = 9
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

r3 = 0
for i in range(7, 27):
    if i % 5 == 0:
        r3 += i * 2
    elif i % 6 == 1:
        r3 -= 1

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **203**

**122.** _chain367_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "embedding":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

stack = []
for x in [9, 4, 7, 4, 1, 2, 8]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

def g(a, b=6):
    return a * b - a // 2

r3 = g(3) + g(7, b=3)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **2**

**123.** _chain512_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 3 + c for c in range(3)] for r in range(3)]
diag = sum(grid[i][i] for i in range(min(3, 3)))
r1 = diag * 2 + grid[-1][-1]

xs = [33, 3, 36, 39, 43, 11, 5, 27, 19]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(9) + fib(6)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **132**

**124.** _chain256_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r1 = fib(8) + fib(5)

grid = [[r * 5 + c for c in range(5)] for r in range(5)]
diag = sum(grid[i][i] for i in range(min(5, 5)))
r2 = diag * 2 + grid[-1][-1]

stack = []
for x in [6, 1, 7, 7, 4, 7, 1]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **74**

**125.** _chain310_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "attention":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

xs = [41, 35, 18, 49, 46, 36, 4, 20, 1]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

r3 = 0
for i in range(3, 12):
    if i % 4 == 0:
        r3 += i * 2
    elif i % 5 == 1:
        r3 -= 1

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **2956**

**126.** _chain726_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=4):
    return a * b - a // 2

r1 = g(6) + g(8, b=2)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(6) + fib(3)

stack = []
for x in [6, 1, 7, 9, 4, 1, 5]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **47**

**127.** _chain674_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
stack = []
for x in [6, 9, 1, 7, 5, 9, 2]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r1 = sum(stack) * len(stack)

def g(a, b=4):
    return a * b - a // 2

r2 = g(7) + g(2, b=2)

n = 6
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **26**

**128.** _chain046_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(3, 17):
    if i % 2 == 0:
        r1 += i * 2
    elif i % 3 == 1:
        r1 -= 1

n = 21
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

stack = []
for x in [6, 6, 2, 5, 2, 4, 5]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **232**

**129.** _chain260_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r1 = fib(11) + fib(8)

stack = []
for x in [4, 3, 7, 7, 7, 2, 4]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

r3 = 0
for i in range(7, 14):
    if i % 5 == 0:
        r3 += i * 2
    elif i % 6 == 1:
        r3 -= 1

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **103**

**130.** _chain027_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(5, 17):
    if i % 3 == 0:
        r1 += i * 2
    elif i % 4 == 1:
        r1 -= 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(7) + fib(4)

def g(a, b=3):
    return a * b - a // 2

r3 = g(6) + g(5, b=2)

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **121**

**131.** _chain257_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r1 = fib(8) + fib(5)

grid = [[r * 4 + c for c in range(4)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 4)))
r2 = diag * 2 + grid[-1][-1]

def g(a, b=5):
    return a * b - a // 2

r3 = g(9) + g(2, b=4)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **52**

**132.** _chain746_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=4):
    return a * b - a // 2

r1 = g(2) + g(4, b=2)

n = 9
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

stack = []
for x in [2, 2, 9, 6, 2, 9, 5]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **14**

**133.** _chain724_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=8):
    return a * b - a // 2

r1 = g(4) + g(3, b=5)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(10) + fib(7)

n = 25
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **135**

**134.** _chain537_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 3 + c for c in range(3)] for r in range(5)]
diag = sum(grid[i][i] for i in range(min(5, 3)))
r1 = diag * 2 + grid[-1][-1]

counts = {}
for ch in "transformer":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

def g(a, b=5):
    return a * b - a // 2

r3 = g(4) + g(2, b=4)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **90**

**135.** _chain371_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "embedding":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

def g(a, b=7):
    return a * b - a // 2

r2 = g(5) + g(9, b=4)

xs = [13, 14, 33, 18, 4, 23, 9, 47, 41]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **774**

**136.** _chain416_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 13
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

xs = [8, 3, 17, 30, 25, 1, 6, 48, 11]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

stack = []
for x in [3, 6, 9, 2, 3, 5, 1]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **97**

**137.** _chain576_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 3 + c for c in range(3)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 3)))
r1 = diag * 2 + grid[-1][-1]

def g(a, b=4):
    return a * b - a // 2

r2 = g(8) + g(4, b=4)

stack = []
for x in [4, 3, 3, 1, 5, 5, 6]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **108**

**138.** _chain352_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "raspberry":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

grid = [[r * 3 + c for c in range(3)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 3)))
r2 = diag * 2 + grid[-1][-1]

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(6) + fib(3)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **67**

**139.** _chain760_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=7):
    return a * b - a // 2

r1 = g(5) + g(6, b=2)

stack = []
for x in [8, 3, 2, 5, 7, 8, 4]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

r3 = 0
for i in range(3, 18):
    if i % 3 == 0:
        r3 += i * 2
    elif i % 4 == 1:
        r3 -= 1

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **57**

**140.** _chain104_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
xs = [48, 7, 11, 18, 3, 44, 16, 34, 21]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r1 = sum(sq) + len(xs)

r2 = 0
for i in range(2, 16):
    if i % 3 == 0:
        r2 += i * 2
    elif i % 4 == 1:
        r2 -= 1

n = 40
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **284**

**141.** _chain721_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=3):
    return a * b - a // 2

r1 = g(8) + g(4, b=3)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(12) + fib(9)

xs = [6, 39, 1, 25, 4, 28, 45, 19, 34]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **1204**

**142.** _chain367_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "benchmark":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

stack = []
for x in [2, 2, 6, 5, 2, 8, 2]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

def g(a, b=8):
    return a * b - a // 2

r3 = g(3) + g(6, b=2)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **30**

**143.** _chain561_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 3 + c for c in range(3)] for r in range(5)]
diag = sum(grid[i][i] for i in range(min(5, 3)))
r1 = diag * 2 + grid[-1][-1]

stack = []
for x in [9, 2, 9, 3, 4, 6, 7]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

xs = [2, 35, 39, 33, 13, 10, 20, 49, 4]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **2539**

**144.** _chain047_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(9, 30):
    if i % 5 == 0:
        r1 += i * 2
    elif i % 6 == 1:
        r1 -= 1

n = 14
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

def g(a, b=3):
    return a * b - a // 2

r3 = g(2) + g(2, b=4)

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **167**

**145.** _chain376_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "perplexity":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

def g(a, b=3):
    return a * b - a // 2

r2 = g(2) + g(7, b=2)

stack = []
for x in [3, 2, 1, 9, 1, 8, 7]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **35**

**146.** _chain163_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
xs = [30, 35, 19, 21, 36, 23, 9, 22, 26]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r1 = sum(sq) + len(xs)

stack = []
for x in [8, 3, 2, 9, 6, 2, 1]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

counts = {}
for ch in "transformer":
    counts[ch] = counts.get(ch, 0) + 1
r3 = max(counts.values()) * len(counts)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **79**

**147.** _chain046_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(5, 25):
    if i % 3 == 0:
        r1 += i * 2
    elif i % 4 == 1:
        r1 -= 1

n = 7
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

stack = []
for x in [6, 5, 6, 2, 5, 2, 9]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **35**

**148.** _chain614_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
stack = []
for x in [7, 9, 4, 8, 7, 3, 2]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r1 = sum(stack) * len(stack)

xs = [36, 15, 40, 17, 44, 26, 46, 32, 47]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

n = 14
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **2715**

**149.** _chain310_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "perplexity":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

xs = [44, 37, 48, 20, 8, 33, 5, 11, 12]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

r3 = 0
for i in range(7, 13):
    if i % 2 == 0:
        r3 += i * 2
    elif i % 3 == 1:
        r3 -= 1

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **155**

**150.** _chain430_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 17
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

counts = {}
for ch in "raspberry":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

r3 = 0
for i in range(6, 23):
    if i % 3 == 0:
        r3 += i * 2
    elif i % 4 == 1:
        r3 -= 1

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **148**

**151.** _chain421_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 12
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(9) + fib(6)

xs = [8, 23, 21, 30, 39, 4, 32, 37, 42]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **2399**

**152.** _chain413_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 40
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

xs = [10, 7, 23, 33, 13, 46, 48, 14, 24]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

counts = {}
for ch in "transformer":
    counts[ch] = counts.get(ch, 0) + 1
r3 = max(counts.values()) * len(counts)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **112**

**153.** _chain467_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 40
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

stack = []
for x in [2, 9, 7, 6, 9, 2, 4]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r2 = sum(stack) * len(stack)

def g(a, b=7):
    return a * b - a // 2

r3 = g(2) + g(8, b=3)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **26**

**154.** _chain571_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 5 + c for c in range(5)] for r in range(3)]
diag = sum(grid[i][i] for i in range(min(3, 5)))
r1 = diag * 2 + grid[-1][-1]

def g(a, b=8):
    return a * b - a // 2

r2 = g(5) + g(9, b=2)

xs = [12, 11, 26, 31, 47, 28, 8, 19, 33]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **1402**

**155.** _chain026_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(5, 23):
    if i % 4 == 0:
        r1 += i * 2
    elif i % 5 == 1:
        r1 -= 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(7) + fib(4)

stack = []
for x in [9, 7, 4, 4, 5, 2, 4]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **174**

**156.** _chain317_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
counts = {}
for ch in "quantization":
    counts[ch] = counts.get(ch, 0) + 1
r1 = max(counts.values()) * len(counts)

xs = [27, 22, 26, 2, 46, 15, 25, 30, 3]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

def g(a, b=7):
    return a * b - a // 2

r3 = g(4) + g(4, b=4)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **852**

**157.** _chain470_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 28
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

def g(a, b=5):
    return a * b - a // 2

r2 = g(8) + g(5, b=4)

r3 = 0
for i in range(6, 24):
    if i % 5 == 0:
        r3 += i * 2
    elif i % 6 == 1:
        r3 -= 1

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **159**

**158.** _chain674_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
stack = []
for x in [9, 9, 7, 6, 1, 1, 8]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r1 = sum(stack) * len(stack)

def g(a, b=4):
    return a * b - a // 2

r2 = g(3) + g(6, b=4)

n = 29
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **334**

**159.** _chain743_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=7):
    return a * b - a // 2

r1 = g(6) + g(8, b=3)

n = 28
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

counts = {}
for ch in "attention":
    counts[ch] = counts.get(ch, 0) + 1
r3 = max(counts.values()) * len(counts)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **95**

**160.** _chain702_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=5):
    return a * b - a // 2

r1 = g(6) + g(2, b=3)

r2 = 0
for i in range(2, 18):
    if i % 2 == 0:
        r2 += i * 2
    elif i % 3 == 1:
        r2 -= 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(7) + fib(4)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **93**

**161.** _chain742_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=3):
    return a * b - a // 2

r1 = g(5) + g(4, b=5)

n = 24
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(12) + fib(9)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **168**

**162.** _chain076_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(8, 19):
    if i % 4 == 0:
        r1 += i * 2
    elif i % 5 == 1:
        r1 -= 1

def g(a, b=7):
    return a * b - a // 2

r2 = g(6) + g(5, b=5)

stack = []
for x in [9, 9, 2, 6, 4, 3, 4]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **138**

**163.** _chain417_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 20
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

xs = [19, 34, 2, 39, 23, 37, 18, 13, 48]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

def g(a, b=4):
    return a * b - a // 2

r3 = g(9) + g(4, b=4)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **1036**

**164.** _chain106_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
xs = [47, 36, 18, 45, 11, 12, 16, 25, 1]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r1 = sum(sq) + len(xs)

r2 = 0
for i in range(6, 22):
    if i % 2 == 0:
        r2 += i * 2
    elif i % 3 == 1:
        r2 -= 1

stack = []
for x in [9, 3, 9, 5, 6, 1, 2]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **97**

**165.** _chain526_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 5 + c for c in range(5)] for r in range(3)]
diag = sum(grid[i][i] for i in range(min(3, 5)))
r1 = diag * 2 + grid[-1][-1]

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(8) + fib(5)

stack = []
for x in [9, 4, 7, 5, 2, 8, 5]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **133**

**166.** _chain052_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(6, 19):
    if i % 3 == 0:
        r1 += i * 2
    elif i % 4 == 1:
        r1 -= 1

grid = [[r * 3 + c for c in range(3)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 3)))
r2 = diag * 2 + grid[-1][-1]

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(9) + fib(6)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **83**

**167.** _chain140_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
xs = [1, 5, 45, 31, 33, 6, 39, 9, 22]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r1 = sum(sq) + len(xs)

n = 9
r2 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r2 += 1

r3 = 0
for i in range(2, 16):
    if i % 4 == 0:
        r3 += i * 2
    elif i % 5 == 1:
        r3 -= 1

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **181**

**168.** _chain435_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 21
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

counts = {}
for ch in "attention":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

grid = [[r * 3 + c for c in range(3)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 3)))
r3 = diag * 2 + grid[-1][-1]

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **60**

**169.** _chain702_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=4):
    return a * b - a // 2

r1 = g(9) + g(3, b=4)

r2 = 0
for i in range(9, 15):
    if i % 2 == 0:
        r2 += i * 2
    elif i % 3 == 1:
        r2 -= 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r3 = fib(6) + fib(3)

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **147**

**170.** _chain635_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
stack = []
for x in [1, 1, 7, 3, 8, 8, 3]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r1 = sum(stack) * len(stack)

counts = {}
for ch in "tokenizer":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

grid = [[r * 4 + c for c in range(4)] for r in range(5)]
diag = sum(grid[i][i] for i in range(min(5, 4)))
r3 = diag * 2 + grid[-1][-1]

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **152**

**171.** _chain724_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def g(a, b=7):
    return a * b - a // 2

r1 = g(5) + g(7, b=5)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(7) + fib(4)

n = 7
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **97**

**172.** _chain104_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
xs = [12, 33, 25, 48, 31, 2, 46, 6, 20]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r1 = sum(sq) + len(xs)

r2 = 0
for i in range(8, 14):
    if i % 3 == 0:
        r2 += i * 2
    elif i % 4 == 1:
        r2 -= 1

n = 29
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **5391**

**173.** _chain537_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
grid = [[r * 3 + c for c in range(3)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 3)))
r1 = diag * 2 + grid[-1][-1]

counts = {}
for ch in "attention":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

def g(a, b=4):
    return a * b - a // 2

r3 = g(6) + g(9, b=5)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **115**

**174.** _chain613_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
stack = []
for x in [9, 8, 1, 7, 1, 3, 3]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r1 = sum(stack) * len(stack)

xs = [14, 19, 45, 37, 20, 21, 42, 11, 28]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r2 = sum(sq) + len(xs)

counts = {}
for ch in "benchmark":
    counts[ch] = counts.get(ch, 0) + 1
r3 = max(counts.values()) * len(counts)

result = r1 + r2 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **1001**

**175.** _chain420_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 36
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(11) + fib(8)

r3 = 0
for i in range(7, 23):
    if i % 3 == 0:
        r3 += i * 2
    elif i % 4 == 1:
        r3 -= 1

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **4**

**176.** _chain037_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(6, 13):
    if i % 2 == 0:
        r1 += i * 2
    elif i % 3 == 1:
        r1 -= 1

counts = {}
for ch in "benchmark":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

def g(a, b=7):
    return a * b - a // 2

r3 = g(5) + g(5, b=2)

result = max(r1, r2, r3) - min(r1, r2, r3)
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **62**

**177.** _chain034_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(4, 21):
    if i % 3 == 0:
        r1 += i * 2
    elif i % 4 == 1:
        r1 -= 1

counts = {}
for ch in "embedding":
    counts[ch] = counts.get(ch, 0) + 1
r2 = max(counts.values()) * len(counts)

n = 26
r3 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r3 += 1

result = r1 * 2 + r2 - r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **238**

**178.** _chain025_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
r1 = 0
for i in range(4, 26):
    if i % 3 == 0:
        r1 += i * 2
    elif i % 4 == 1:
        r1 -= 1

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r2 = fib(9) + fib(6)

grid = [[r * 4 + c for c in range(4)] for r in range(4)]
diag = sum(grid[i][i] for i in range(min(4, 4)))
r3 = diag * 2 + grid[-1][-1]

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **129**

**179.** _chain271_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

r1 = fib(7) + fib(4)

def g(a, b=7):
    return a * b - a // 2

r2 = g(5) + g(9, b=3)

xs = [33, 24, 37, 9, 3, 27, 26, 8, 22]
odd = sorted(x for x in xs if x % 2 == 1)
sq = [y * y for y in odd[:3]]
r3 = sum(sq) + len(xs)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **900**

**180.** _chain406_

```
Q: What number does the following Python program print? Trace every part carefully.

```python
n = 18
r1 = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    r1 += 1

r2 = 0
for i in range(6, 22):
    if i % 2 == 0:
        r2 += i * 2
    elif i % 3 == 1:
        r2 -= 1

stack = []
for x in [4, 5, 4, 7, 2, 6, 8]:
    if stack and stack[-1] < x:
        stack.pop()
    else:
        stack.append(x)
r3 = sum(stack) * len(stack)

result = (r1 + r2) % 97 + r3
print(abs(result))
```
A: Let's trace the program step by step.
```
Expected: **39**

## Logic puzzles (60 prompts, about 110 tokens on average)

**181.** _ordering_

```
Q: There are 10 friends: Ana, Dara, Goran, Hana, Kofi, Mateo, Priya, Rosa, Sven, Tariq. Nobody has the same height. Priya is taller than Kofi. Goran is shorter than Mateo. Tariq is taller than Hana. Mateo is taller than Goran. Dara is shorter than Sven. Kofi is taller than Tariq. Sven is taller than Mateo. Rosa is taller than Priya. Hana is taller than Sven. Goran is taller than Dara. Ana is taller than Rosa. Who is the second tallest?
A: Let's think step by step.
```
Expected: **Rosa**

**182.** _calendar_

```
Q: Today is Saturday. A product launch is scheduled 81 days from today. The team then postpones it by 4 weeks. Later, the manager decides to move it 9 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Monday**

**183.** _deduction_

```
Q: Four neighbours, Ben, Dara, Quinn, Rosa, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The person in the red house owns the dog. Ben lives in the green house. Dara does not live in the yellow house. The owner of the cat drinks tea. The person in the green house owns the parrot. Rosa does not own the dog. Dara never drinks juice. The owner of the dog drinks juice. Ben never drinks milk. The person in the blue house owns the cat. Which pet does Quinn own?
A: Let's think step by step.
```
Expected: **dog**

**184.** _ordering_

```
Q: There are 9 friends: Ben, Dara, Eli, Goran, Kofi, Mateo, Priya, Quinn, Rosa. Nobody has the same height. Quinn is shorter than Ben. Rosa is taller than Goran. Goran is shorter than Eli. Goran is shorter than Quinn. Dara is taller than Rosa. Dara is shorter than Priya. Mateo is taller than Ben. Priya is taller than Mateo. Ben is taller than Quinn. Quinn is taller than Eli. Kofi is taller than Priya. Eli is taller than Dara. Who is the fifth tallest?
A: Let's think step by step.
```
Expected: **Quinn**

**185.** _calendar_

```
Q: Today is Tuesday. A product launch is scheduled 102 days from today. The team then postpones it by 6 weeks. Later, the manager decides to move it 6 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Sunday**

**186.** _deduction_

```
Q: Four neighbours, Joy, Lena, Nadia, Sven, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The person in the green house owns the parrot. The owner of the rabbit drinks coffee. Sven never drinks milk. Joy does not own the dog. Sven does not live in the blue house. Lena lives in the green house. The owner of the parrot drinks tea. The person in the red house owns the dog. Joy does not live in the blue house. Joy never drinks coffee. What does Sven drink?
A: Let's think step by step.
```
Expected: **juice**

**187.** _ordering_

```
Q: There are 9 friends: Ana, Hana, Mateo, Nadia, Priya, Quinn, Rosa, Sven, Tariq. Nobody has the same height. Ana is shorter than Priya. Hana is taller than Tariq. Nadia is taller than Mateo. Rosa is shorter than Mateo. Ana is taller than Nadia. Mateo is taller than Rosa. Tariq is taller than Ana. Rosa is shorter than Tariq. Hana is shorter than Priya. Sven is taller than Quinn. Rosa is taller than Sven. Priya is taller than Hana. Who is the sixth tallest?
A: Let's think step by step.
```
Expected: **Mateo**

**188.** _calendar_

```
Q: Today is Sunday. A product launch is scheduled 109 days from today. The team then postpones it by 3 weeks. Later, the manager decides to move it 6 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Friday**

**189.** _deduction_

```
Q: Four neighbours, Chen, Goran, Joy, Nadia, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Chen does not live in the blue house. The person in the green house owns the parrot. Joy lives in the red house. The owner of the dog drinks juice. The owner of the rabbit drinks milk. Nadia does not own the dog. The owner of the parrot drinks tea. Nadia does not own the parrot. Nadia does not own the cat. Goran never drinks coffee. Joy never drinks coffee. Which pet does Joy own?
A: Let's think step by step.
```
Expected: **dog**

**190.** _ordering_

```
Q: There are 9 friends: Ben, Fatima, Hana, Joy, Kofi, Omar, Quinn, Rosa, Tariq. Nobody has the same height. Fatima is taller than Tariq. Tariq is shorter than Kofi. Hana is taller than Quinn. Rosa is taller than Joy. Rosa is shorter than Quinn. Quinn is taller than Kofi. Tariq is taller than Rosa. Omar is taller than Ben. Joy is taller than Omar. Kofi is taller than Fatima. Tariq is shorter than Kofi. Rosa is shorter than Fatima. Who is the seventh tallest?
A: Let's think step by step.
```
Expected: **Joy**

**191.** _calendar_

```
Q: Today is Sunday. A product launch is scheduled 43 days from today. The team then postpones it by 7 weeks. Later, the manager decides to move it 11 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Thursday**

**192.** _deduction_

```
Q: Four neighbours, Eli, Lena, Mateo, Rosa, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The person in the yellow house owns the parrot. Rosa does not live in the yellow house. The person in the green house owns the cat. Mateo lives in the blue house. The owner of the rabbit drinks milk. The owner of the dog drinks coffee. Lena does not live in the red house. Rosa does not own the rabbit. Mateo never drinks milk. The owner of the parrot drinks juice. Which pet does Rosa own?
A: Let's think step by step.
```
Expected: **cat**

**193.** _ordering_

```
Q: There are 9 friends: Dara, Fatima, Goran, Joy, Kofi, Lena, Nadia, Rosa, Tariq. Nobody has the same height. Joy is shorter than Fatima. Fatima is taller than Kofi. Goran is taller than Fatima. Rosa is taller than Goran. Nadia is taller than Rosa. Kofi is taller than Lena. Dara is taller than Nadia. Lena is shorter than Nadia. Lena is taller than Joy. Nadia is shorter than Dara. Tariq is taller than Dara. Who is the sixth tallest?
A: Let's think step by step.
```
Expected: **Fatima**

**194.** _calendar_

```
Q: Today is Monday. A product launch is scheduled 115 days from today. The team then postpones it by 7 weeks. Later, the manager decides to move it 1 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Wednesday**

**195.** _deduction_

```
Q: Four neighbours, Chen, Fatima, Ivan, Tariq, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Tariq does not own the cat. The owner of the rabbit drinks coffee. The owner of the parrot drinks tea. Tariq never drinks tea. Ivan lives in the blue house. The person in the red house owns the parrot. Ivan never drinks juice. Tariq never drinks juice. The owner of the dog drinks juice. Chen lives in the yellow house. What does Tariq drink?
A: Let's think step by step.
```
Expected: **coffee**

**196.** _ordering_

```
Q: There are 10 friends: Ben, Dara, Hana, Ivan, Lena, Omar, Priya, Quinn, Rosa, Tariq. Nobody has the same height. Tariq is taller than Dara. Quinn is taller than Lena. Ben is taller than Quinn. Hana is taller than Ben. Omar is taller than Ivan. Tariq is shorter than Quinn. Lena is taller than Tariq. Priya is shorter than Tariq. Dara is taller than Rosa. Ivan is taller than Priya. Rosa is taller than Omar. Ivan is shorter than Ben. Who is the seventh tallest?
A: Let's think step by step.
```
Expected: **Rosa**

**197.** _calendar_

```
Q: Today is Sunday. A product launch is scheduled 19 days from today. The team then postpones it by 5 weeks. Later, the manager decides to move it 2 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Wednesday**

**198.** _deduction_

```
Q: Four neighbours, Ben, Joy, Mateo, Sven, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The owner of the dog drinks tea. The person in the red house owns the dog. Mateo does not own the rabbit. Sven does not live in the green house. Sven does not live in the yellow house. The owner of the parrot drinks coffee. Sven never drinks coffee. Joy never drinks milk. Mateo does not own the cat. The person in the blue house owns the parrot. The person in the green house owns the cat. Ben does not live in the green house. Which pet does Joy own?
A: Let's think step by step.
```
Expected: **cat**

**199.** _ordering_

```
Q: There are 10 friends: Ben, Chen, Dara, Fatima, Goran, Hana, Ivan, Nadia, Priya, Rosa. Nobody has the same height. Goran is taller than Hana. Hana is shorter than Rosa. Nadia is taller than Rosa. Fatima is taller than Chen. Chen is taller than Ben. Hana is taller than Priya. Hana is shorter than Nadia. Rosa is taller than Goran. Nadia is shorter than Ben. Ben is taller than Nadia. Ivan is taller than Fatima. Priya is taller than Dara. Who is the seventh tallest?
A: Let's think step by step.
```
Expected: **Goran**

**200.** _calendar_

```
Q: Today is Tuesday. A product launch is scheduled 55 days from today. The team then postpones it by 8 weeks. Later, the manager decides to move it 5 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Wednesday**

**201.** _deduction_

```
Q: Four neighbours, Eli, Kofi, Quinn, Rosa, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Quinn does not live in the yellow house. The person in the green house owns the rabbit. Kofi lives in the blue house. The owner of the parrot drinks coffee. The owner of the dog drinks juice. Rosa lives in the red house. The person in the red house owns the cat. The owner of the rabbit drinks tea. The person in the blue house owns the parrot. Which pet does Rosa own?
A: Let's think step by step.
```
Expected: **cat**

**202.** _ordering_

```
Q: There are 7 friends: Eli, Hana, Joy, Omar, Priya, Quinn, Tariq. Nobody has the same height. Tariq is taller than Hana. Quinn is taller than Tariq. Joy is taller than Priya. Joy is shorter than Quinn. Hana is shorter than Eli. Eli is taller than Quinn. Joy is shorter than Quinn. Hana is shorter than Tariq. Omar is taller than Eli. Hana is taller than Joy. Who is the sixth tallest?
A: Let's think step by step.
```
Expected: **Joy**

**203.** _calendar_

```
Q: Today is Thursday. A product launch is scheduled 72 days from today. The team then postpones it by 8 weeks. Later, the manager decides to move it 5 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Monday**

**204.** _deduction_

```
Q: Four neighbours, Ben, Goran, Lena, Mateo, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Lena lives in the red house. The owner of the rabbit drinks tea. Goran does not own the parrot. The owner of the dog drinks coffee. Ben lives in the blue house. Lena does not own the cat. The owner of the cat drinks milk. The person in the blue house owns the rabbit. Lena does not own the parrot. Mateo lives in the yellow house. What does Ben drink?
A: Let's think step by step.
```
Expected: **tea**

**205.** _ordering_

```
Q: There are 9 friends: Ben, Eli, Goran, Hana, Joy, Lena, Quinn, Sven, Tariq. Nobody has the same height. Hana is shorter than Quinn. Tariq is taller than Goran. Hana is taller than Tariq. Joy is taller than Ben. Ben is shorter than Eli. Sven is shorter than Eli. Quinn is taller than Hana. Goran is taller than Eli. Sven is taller than Joy. Lena is taller than Sven. Goran is shorter than Quinn. Eli is taller than Lena. Who is the third tallest?
A: Let's think step by step.
```
Expected: **Tariq**

**206.** _calendar_

```
Q: Today is Wednesday. A product launch is scheduled 23 days from today. The team then postpones it by 5 weeks. Later, the manager decides to move it 8 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Thursday**

**207.** _deduction_

```
Q: Four neighbours, Ana, Chen, Dara, Quinn, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The person in the green house owns the rabbit. Ana does not own the parrot. The person in the red house owns the cat. The owner of the rabbit drinks coffee. The owner of the parrot drinks tea. Quinn lives in the red house. Ana lives in the yellow house. Ana never drinks juice. Dara does not own the rabbit. What does Chen drink?
A: Let's think step by step.
```
Expected: **coffee**

**208.** _ordering_

```
Q: There are 9 friends: Ben, Fatima, Kofi, Nadia, Omar, Quinn, Rosa, Sven, Tariq. Nobody has the same height. Sven is taller than Omar. Kofi is shorter than Sven. Rosa is taller than Ben. Ben is taller than Nadia. Quinn is shorter than Omar. Nadia is taller than Tariq. Quinn is taller than Kofi. Kofi is shorter than Quinn. Fatima is taller than Quinn. Quinn is shorter than Fatima. Tariq is taller than Sven. Omar is taller than Fatima. Who is the second tallest?
A: Let's think step by step.
```
Expected: **Ben**

**209.** _calendar_

```
Q: Today is Sunday. A product launch is scheduled 53 days from today. The team then postpones it by 7 weeks. Later, the manager decides to move it 11 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Sunday**

**210.** _deduction_

```
Q: Four neighbours, Dara, Eli, Priya, Tariq, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Tariq does not own the dog. Dara never drinks juice. The person in the red house owns the rabbit. The owner of the parrot drinks milk. Dara does not live in the blue house. The owner of the rabbit drinks coffee. Eli lives in the red house. The person in the green house owns the cat. The person in the blue house owns the dog. The owner of the dog drinks tea. What does Dara drink?
A: Let's think step by step.
```
Expected: **milk**

**211.** _ordering_

```
Q: There are 9 friends: Ana, Ben, Chen, Eli, Ivan, Joy, Kofi, Rosa, Sven. Nobody has the same height. Joy is taller than Ben. Rosa is taller than Kofi. Ben is shorter than Joy. Chen is taller than Sven. Sven is taller than Joy. Eli is shorter than Ivan. Ana is taller than Eli. Ben is taller than Ana. Ivan is taller than Chen. Ben is shorter than Rosa. Chen is shorter than Kofi. Kofi is taller than Ivan. Who is the fifth tallest?
A: Let's think step by step.
```
Expected: **Sven**

**212.** _calendar_

```
Q: Today is Saturday. A product launch is scheduled 37 days from today. The team then postpones it by 5 weeks. Later, the manager decides to move it 5 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Wednesday**

**213.** _deduction_

```
Q: Four neighbours, Eli, Fatima, Hana, Ivan, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Ivan never drinks milk. Ivan lives in the green house. The person in the blue house owns the parrot. Fatima lives in the red house. The owner of the cat drinks tea. Hana lives in the yellow house. The person in the green house owns the dog. The owner of the parrot drinks juice. Fatima never drinks milk. Which pet does Hana own?
A: Let's think step by step.
```
Expected: **rabbit**

**214.** _ordering_

```
Q: There are 8 friends: Chen, Dara, Eli, Fatima, Hana, Kofi, Quinn, Sven. Nobody has the same height. Quinn is taller than Chen. Chen is taller than Dara. Sven is shorter than Dara. Eli is shorter than Chen. Kofi is taller than Quinn. Fatima is taller than Sven. Dara is taller than Fatima. Sven is shorter than Dara. Eli is taller than Hana. Sven is taller than Eli. Who is the second tallest?
A: Let's think step by step.
```
Expected: **Quinn**

**215.** _calendar_

```
Q: Today is Saturday. A product launch is scheduled 41 days from today. The team then postpones it by 3 weeks. Later, the manager decides to move it 5 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Sunday**

**216.** _deduction_

```
Q: Four neighbours, Kofi, Nadia, Priya, Quinn, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Nadia does not own the rabbit. The owner of the dog drinks juice. Quinn never drinks milk. Priya lives in the red house. The person in the yellow house owns the cat. The owner of the parrot drinks coffee. The person in the red house owns the dog. Kofi does not own the rabbit. Nadia lives in the blue house. What does Nadia drink?
A: Let's think step by step.
```
Expected: **coffee**

**217.** _ordering_

```
Q: There are 9 friends: Ana, Ben, Chen, Fatima, Kofi, Omar, Quinn, Rosa, Sven. Nobody has the same height. Omar is shorter than Kofi. Sven is taller than Rosa. Fatima is taller than Ana. Kofi is taller than Chen. Omar is taller than Ben. Chen is taller than Fatima. Quinn is shorter than Omar. Ben is taller than Sven. Rosa is taller than Quinn. Omar is shorter than Kofi. Ana is taller than Omar. Who is the eighth tallest?
A: Let's think step by step.
```
Expected: **Rosa**

**218.** _calendar_

```
Q: Today is Wednesday. A product launch is scheduled 71 days from today. The team then postpones it by 5 weeks. Later, the manager decides to move it 6 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Friday**

**219.** _deduction_

```
Q: Four neighbours, Ben, Goran, Ivan, Priya, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Goran lives in the red house. The owner of the dog drinks tea. Goran does not own the cat. The person in the blue house owns the rabbit. Ben does not own the dog. Ben never drinks milk. The owner of the parrot drinks juice. The person in the yellow house owns the dog. Ivan lives in the green house. Which pet does Ben own?
A: Let's think step by step.
```
Expected: **rabbit**

**220.** _ordering_

```
Q: There are 9 friends: Ben, Chen, Eli, Fatima, Hana, Kofi, Lena, Priya, Sven. Nobody has the same height. Lena is taller than Chen. Sven is taller than Ben. Eli is taller than Lena. Sven is shorter than Lena. Ben is taller than Hana. Priya is taller than Sven. Priya is shorter than Lena. Kofi is taller than Priya. Kofi is shorter than Eli. Hana is taller than Fatima. Chen is taller than Kofi. Priya is shorter than Eli. Who is the third tallest?
A: Let's think step by step.
```
Expected: **Chen**

**221.** _calendar_

```
Q: Today is Thursday. A product launch is scheduled 40 days from today. The team then postpones it by 9 weeks. Later, the manager decides to move it 8 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Monday**

**222.** _deduction_

```
Q: Four neighbours, Joy, Quinn, Rosa, Sven, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Rosa lives in the green house. The person in the blue house owns the dog. The owner of the rabbit drinks juice. Sven never drinks tea. The owner of the parrot drinks tea. Rosa never drinks tea. Quinn lives in the blue house. The owner of the cat drinks milk. Sven lives in the red house. Rosa never drinks juice. What does Joy drink?
A: Let's think step by step.
```
Expected: **tea**

**223.** _ordering_

```
Q: There are 7 friends: Dara, Fatima, Goran, Hana, Kofi, Lena, Nadia. Nobody has the same height. Fatima is taller than Kofi. Kofi is taller than Lena. Kofi is shorter than Hana. Lena is taller than Nadia. Lena is shorter than Fatima. Nadia is taller than Goran. Hana is taller than Fatima. Kofi is shorter than Hana. Dara is taller than Hana. Who is the fourth tallest?
A: Let's think step by step.
```
Expected: **Kofi**

**224.** _calendar_

```
Q: Today is Tuesday. A product launch is scheduled 75 days from today. The team then postpones it by 8 weeks. Later, the manager decides to move it 12 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Tuesday**

**225.** _deduction_

```
Q: Four neighbours, Dara, Hana, Omar, Sven, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Sven lives in the red house. The owner of the cat drinks milk. The owner of the dog drinks tea. The owner of the parrot drinks juice. The person in the green house owns the dog. Dara never drinks juice. Sven never drinks juice. The person in the blue house owns the cat. Hana lives in the blue house. What does Sven drink?
A: Let's think step by step.
```
Expected: **coffee**

**226.** _ordering_

```
Q: There are 9 friends: Chen, Dara, Hana, Ivan, Lena, Omar, Priya, Quinn, Sven. Nobody has the same height. Quinn is taller than Sven. Hana is taller than Priya. Sven is shorter than Chen. Priya is taller than Dara. Sven is taller than Omar. Omar is taller than Ivan. Hana is shorter than Quinn. Ivan is taller than Hana. Dara is taller than Lena. Dara is shorter than Chen. Priya is shorter than Hana. Chen is taller than Quinn. Who is the third tallest?
A: Let's think step by step.
```
Expected: **Sven**

**227.** _calendar_

```
Q: Today is Saturday. A product launch is scheduled 58 days from today. The team then postpones it by 2 weeks. Later, the manager decides to move it 1 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Sunday**

**228.** _deduction_

```
Q: Four neighbours, Dara, Mateo, Omar, Quinn, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Mateo lives in the red house. Dara lives in the blue house. The person in the yellow house owns the cat. The owner of the cat drinks coffee. The owner of the dog drinks milk. The person in the green house owns the parrot. Mateo does not own the rabbit. The owner of the parrot drinks tea. Quinn never drinks tea. Which pet does Omar own?
A: Let's think step by step.
```
Expected: **parrot**

**229.** _ordering_

```
Q: There are 10 friends: Ben, Eli, Goran, Hana, Joy, Lena, Mateo, Nadia, Omar, Sven. Nobody has the same height. Hana is taller than Lena. Joy is taller than Eli. Sven is taller than Hana. Sven is shorter than Omar. Omar is taller than Nadia. Nadia is taller than Goran. Ben is taller than Joy. Lena is shorter than Omar. Lena is taller than Mateo. Lena is shorter than Nadia. Goran is taller than Sven. Eli is taller than Omar. Who is the seventh tallest?
A: Let's think step by step.
```
Expected: **Sven**

**230.** _calendar_

```
Q: Today is Friday. A product launch is scheduled 19 days from today. The team then postpones it by 7 weeks. Later, the manager decides to move it 11 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Saturday**

**231.** _deduction_

```
Q: Four neighbours, Joy, Kofi, Nadia, Rosa, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). The owner of the rabbit drinks coffee. Kofi lives in the blue house. The person in the blue house owns the rabbit. The owner of the dog drinks juice. Rosa does not live in the yellow house. Nadia lives in the green house. The owner of the cat drinks tea. The person in the red house owns the cat. Joy does not own the dog. Which pet does Rosa own?
A: Let's think step by step.
```
Expected: **cat**

**232.** _ordering_

```
Q: There are 8 friends: Ana, Ben, Fatima, Ivan, Joy, Kofi, Sven, Tariq. Nobody has the same height. Joy is taller than Kofi. Sven is taller than Ben. Joy is shorter than Fatima. Ana is taller than Joy. Kofi is taller than Ivan. Fatima is taller than Ana. Kofi is shorter than Fatima. Ben is taller than Fatima. Ivan is taller than Tariq. Who is the fourth tallest?
A: Let's think step by step.
```
Expected: **Ana**

**233.** _calendar_

```
Q: Today is Monday. A product launch is scheduled 88 days from today. The team then postpones it by 2 weeks. Later, the manager decides to move it 3 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Tuesday**

**234.** _deduction_

```
Q: Four neighbours, Ana, Ivan, Mateo, Sven, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Mateo does not own the cat. The owner of the cat drinks milk. Ana lives in the blue house. The owner of the parrot drinks juice. Sven lives in the green house. The person in the green house owns the rabbit. Ana does not own the parrot. The person in the yellow house owns the cat. Ana never drinks tea. Which pet does Ivan own?
A: Let's think step by step.
```
Expected: **cat**

**235.** _ordering_

```
Q: There are 9 friends: Ben, Dara, Eli, Hana, Ivan, Mateo, Nadia, Omar, Quinn. Nobody has the same height. Omar is taller than Eli. Ivan is shorter than Eli. Ivan is taller than Mateo. Mateo is shorter than Ben. Ben is taller than Hana. Eli is taller than Ben. Quinn is shorter than Ben. Dara is taller than Ivan. Nadia is taller than Dara. Hana is taller than Nadia. Mateo is taller than Quinn. Who is the fifth tallest?
A: Let's think step by step.
```
Expected: **Nadia**

**236.** _calendar_

```
Q: Today is Monday. A product launch is scheduled 117 days from today. The team then postpones it by 2 weeks. Later, the manager decides to move it 7 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Saturday**

**237.** _deduction_

```
Q: Four neighbours, Ben, Chen, Ivan, Tariq, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Chen never drinks tea. The owner of the rabbit drinks coffee. Ivan lives in the blue house. Tariq lives in the green house. The person in the blue house owns the dog. The owner of the cat drinks juice. The person in the yellow house owns the rabbit. Chen does not own the rabbit. The owner of the dog drinks milk. What does Chen drink?
A: Let's think step by step.
```
Expected: **juice**

**238.** _ordering_

```
Q: There are 10 friends: Ben, Chen, Eli, Goran, Hana, Joy, Mateo, Nadia, Priya, Sven. Nobody has the same height. Ben is taller than Eli. Mateo is taller than Priya. Chen is taller than Joy. Nadia is shorter than Mateo. Nadia is shorter than Sven. Hana is taller than Ben. Priya is taller than Hana. Nadia is taller than Goran. Eli is taller than Chen. Goran is shorter than Nadia. Sven is taller than Mateo. Joy is taller than Nadia. Who is the fifth tallest?
A: Let's think step by step.
```
Expected: **Ben**

**239.** _calendar_

```
Q: Today is Tuesday. A product launch is scheduled 92 days from today. The team then postpones it by 6 weeks. Later, the manager decides to move it 11 days earlier than the postponed date. On what day of the week is the launch now?
A: Let's think step by step.
```
Expected: **Saturday**

**240.** _deduction_

```
Q: Four neighbours, Ivan, Joy, Omar, Tariq, each live in a different house (red, green, blue or yellow), each own a different pet (cat, dog, parrot or rabbit) and each prefer a different drink (tea, coffee, milk or juice). Ivan lives in the green house. The owner of the rabbit drinks juice. Ivan never drinks tea. Joy does not live in the yellow house. The person in the red house owns the cat. Tariq lives in the red house. The person in the green house owns the parrot. The owner of the dog drinks coffee. Omar never drinks coffee. What does Ivan drink?
A: Let's think step by step.
```
Expected: **milk**

## 16-shot algorithmic tasks (60 prompts, about 158 tokens on average)

**241.** _binary_

```
Decimal: 24
Binary: 11000

Decimal: 297
Binary: 100101001

Decimal: 258
Binary: 100000010

Decimal: 451
Binary: 111000011

Decimal: 178
Binary: 10110010

Decimal: 182
Binary: 10110110

Decimal: 257
Binary: 100000001

Decimal: 248
Binary: 11111000

Decimal: 407
Binary: 110010111

Decimal: 200
Binary: 11001000

Decimal: 398
Binary: 110001110

Decimal: 184
Binary: 10111000

Decimal: 180
Binary: 10110100

Decimal: 16
Binary: 10000

Decimal: 435
Binary: 110110011

Decimal: 450
Binary: 111000010

Decimal: 252
Binary:
```
Expected: **11111100**

**242.** _reverse_

```
Word: pencil
Reversed: licnep

Word: orchard
Reversed: drahcro

Word: cabinet
Reversed: tenibac

Word: kitchen
Reversed: nehctik

Word: marble
Reversed: elbram

Word: pirate
Reversed: etarip

Word: library
Reversed: yrarbil

Word: jungle
Reversed: elgnuj

Word: biscuit
Reversed: tiucsib

Word: basket
Reversed: teksab

Word: dolphin
Reversed: nihplod

Word: harbor
Reversed: robrah

Word: compass
Reversed: ssapmoc

Word: island
Reversed: dnalsi

Word: garden
Reversed: nedrag

Word: rocket
Reversed: tekcor

Word: blanket
Reversed:
```
Expected: **teknalb**

**243.** _sort_

```
Numbers: 22, 91, 63, 84, 71, 77
Sorted: 22, 63, 71, 77, 84, 91

Numbers: 2, 32, 57, 13, 71, 96
Sorted: 2, 13, 32, 57, 71, 96

Numbers: 92, 51, 37, 34, 43, 22
Sorted: 22, 34, 37, 43, 51, 92

Numbers: 58, 30, 27, 10, 14, 18
Sorted: 10, 14, 18, 27, 30, 58

Numbers: 95, 84, 36, 4, 93, 57
Sorted: 4, 36, 57, 84, 93, 95

Numbers: 30, 10, 26, 19, 48, 11
Sorted: 10, 11, 19, 26, 30, 48

Numbers: 76, 44, 41, 31, 60, 45
Sorted: 31, 41, 44, 45, 60, 76

Numbers: 77, 52, 85, 19, 68, 83
Sorted: 19, 52, 68, 77, 83, 85

Numbers: 82, 14, 36, 12, 4, 60
Sorted: 4, 12, 14, 36, 60, 82

Numbers: 86, 95, 64, 91, 23, 78
Sorted: 23, 64, 78, 86, 91, 95

Numbers: 49, 34, 57, 61, 28, 35
Sorted: 28, 34, 35, 49, 57, 61

Numbers: 19, 55, 50, 10, 47, 52
Sorted: 10, 19, 47, 50, 52, 55

Numbers: 73, 47, 27, 53, 91, 81
Sorted: 27, 47, 53, 73, 81, 91

Numbers: 65, 51, 95, 29, 20, 21
Sorted: 20, 21, 29, 51, 65, 95

Numbers: 24, 81, 89, 96, 7, 12
Sorted: 7, 12, 24, 81, 89, 96

Numbers: 19, 28, 41, 73, 9, 74
Sorted: 9, 19, 28, 41, 73, 74

Numbers: 68, 10, 39, 87, 88, 64
Sorted:
```
Expected: **10, 39, 64, 68, 87, 88**

**244.** _add4_

```
Sum: 9439 + 7418
Result: 16857

Sum: 3013 + 3037
Result: 6050

Sum: 9111 + 2685
Result: 11796

Sum: 6588 + 6787
Result: 13375

Sum: 2430 + 9405
Result: 11835

Sum: 2613 + 1008
Result: 3621

Sum: 4778 + 2776
Result: 7554

Sum: 8765 + 9145
Result: 17910

Sum: 2945 + 3378
Result: 6323

Sum: 3011 + 3751
Result: 6762

Sum: 1096 + 8631
Result: 9727

Sum: 2534 + 3638
Result: 6172

Sum: 7658 + 7452
Result: 15110

Sum: 5793 + 9564
Result: 15357

Sum: 3169 + 9437
Result: 12606

Sum: 6404 + 2984
Result: 9388

Sum: 2793 + 2696
Result:
```
Expected: **5489**

**245.** _vowels_

```
Word: pencil
Vowel count: 2

Word: window
Vowel count: 2

Word: blanket
Vowel count: 2

Word: jungle
Vowel count: 2

Word: orchard
Vowel count: 2

Word: island
Vowel count: 2

Word: falcon
Vowel count: 2

Word: trumpet
Vowel count: 2

Word: garden
Vowel count: 2

Word: monster
Vowel count: 2

Word: tunnel
Vowel count: 2

Word: meadow
Vowel count: 3

Word: rocket
Vowel count: 2

Word: thunder
Vowel count: 2

Word: volcano
Vowel count: 3

Word: kitchen
Vowel count: 2

Word: basket
Vowel count:
```
Expected: **2**

**246.** _caesar_

```
Plain: orchard
Shifted by three: rufkdug

Plain: marble
Shifted by three: pdueoh

Plain: cabinet
Shifted by three: fdelqhw

Plain: tunnel
Shifted by three: wxqqho

Plain: trumpet
Shifted by three: wuxpshw

Plain: pirate
Shifted by three: sludwh

Plain: window
Shifted by three: zlqgrz

Plain: silver
Shifted by three: vloyhu

Plain: pencil
Shifted by three: shqflo

Plain: candle
Shifted by three: fdqgoh

Plain: compass
Shifted by three: frpsdvv

Plain: library
Shifted by three: oleudub

Plain: kitchen
Shifted by three: nlwfkhq

Plain: lantern
Shifted by three: odqwhuq

Plain: jungle
Shifted by three: mxqjoh

Plain: rocket
Shifted by three: urfnhw

Plain: harbor
Shifted by three:
```
Expected: **kdueru**

**247.** _binary_

```
Decimal: 230
Binary: 11100110

Decimal: 259
Binary: 100000011

Decimal: 474
Binary: 111011010

Decimal: 19
Binary: 10011

Decimal: 304
Binary: 100110000

Decimal: 344
Binary: 101011000

Decimal: 305
Binary: 100110001

Decimal: 139
Binary: 10001011

Decimal: 417
Binary: 110100001

Decimal: 138
Binary: 10001010

Decimal: 275
Binary: 100010011

Decimal: 342
Binary: 101010110

Decimal: 309
Binary: 100110101

Decimal: 379
Binary: 101111011

Decimal: 99
Binary: 1100011

Decimal: 469
Binary: 111010101

Decimal: 146
Binary:
```
Expected: **10010010**

**248.** _reverse_

```
Word: compass
Reversed: ssapmoc

Word: meadow
Reversed: wodaem

Word: tunnel
Reversed: lennut

Word: harbor
Reversed: robrah

Word: monster
Reversed: retsnom

Word: lantern
Reversed: nretnal

Word: biscuit
Reversed: tiucsib

Word: jungle
Reversed: elgnuj

Word: blanket
Reversed: teknalb

Word: garden
Reversed: nedrag

Word: island
Reversed: dnalsi

Word: dolphin
Reversed: nihplod

Word: trumpet
Reversed: tepmurt

Word: thunder
Reversed: rednuht

Word: planet
Reversed: tenalp

Word: window
Reversed: wodniw

Word: violin
Reversed:
```
Expected: **niloiv**

**249.** _sort_

```
Numbers: 92, 95, 47, 85, 18, 94
Sorted: 18, 47, 85, 92, 94, 95

Numbers: 39, 46, 11, 54, 23, 15
Sorted: 11, 15, 23, 39, 46, 54

Numbers: 4, 45, 33, 93, 91, 98
Sorted: 4, 33, 45, 91, 93, 98

Numbers: 29, 85, 39, 3, 90, 35
Sorted: 3, 29, 35, 39, 85, 90

Numbers: 14, 7, 1, 62, 67, 13
Sorted: 1, 7, 13, 14, 62, 67

Numbers: 73, 47, 59, 12, 42, 31
Sorted: 12, 31, 42, 47, 59, 73

Numbers: 38, 69, 71, 24, 62, 68
Sorted: 24, 38, 62, 68, 69, 71

Numbers: 62, 41, 63, 19, 1, 67
Sorted: 1, 19, 41, 62, 63, 67

Numbers: 85, 76, 86, 68, 89, 47
Sorted: 47, 68, 76, 85, 86, 89

Numbers: 86, 94, 41, 76, 25, 30
Sorted: 25, 30, 41, 76, 86, 94

Numbers: 71, 17, 63, 46, 97, 28
Sorted: 17, 28, 46, 63, 71, 97

Numbers: 28, 69, 81, 78, 68, 31
Sorted: 28, 31, 68, 69, 78, 81

Numbers: 26, 81, 97, 31, 13, 51
Sorted: 13, 26, 31, 51, 81, 97

Numbers: 94, 17, 1, 60, 46, 29
Sorted: 1, 17, 29, 46, 60, 94

Numbers: 39, 85, 53, 75, 41, 67
Sorted: 39, 41, 53, 67, 75, 85

Numbers: 87, 28, 1, 38, 97, 80
Sorted: 1, 28, 38, 80, 87, 97

Numbers: 38, 35, 51, 76, 65, 96
Sorted:
```
Expected: **35, 38, 51, 65, 76, 96**

**250.** _add4_

```
Sum: 5203 + 4525
Result: 9728

Sum: 1347 + 4449
Result: 5796

Sum: 8961 + 7316
Result: 16277

Sum: 4866 + 1491
Result: 6357

Sum: 7433 + 5788
Result: 13221

Sum: 4760 + 7522
Result: 12282

Sum: 2536 + 5422
Result: 7958

Sum: 1610 + 2004
Result: 3614

Sum: 1998 + 8251
Result: 10249

Sum: 3698 + 3931
Result: 7629

Sum: 2919 + 6631
Result: 9550

Sum: 3558 + 6670
Result: 10228

Sum: 1971 + 9909
Result: 11880

Sum: 5684 + 4404
Result: 10088

Sum: 9540 + 2271
Result: 11811

Sum: 9648 + 9951
Result: 19599

Sum: 8091 + 6392
Result:
```
Expected: **14483**

**251.** _vowels_

```
Word: marble
Vowel count: 2

Word: monster
Vowel count: 2

Word: rocket
Vowel count: 2

Word: lantern
Vowel count: 2

Word: tunnel
Vowel count: 2

Word: window
Vowel count: 2

Word: garden
Vowel count: 2

Word: basket
Vowel count: 2

Word: jungle
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: volcano
Vowel count: 3

Word: pirate
Vowel count: 3

Word: island
Vowel count: 2

Word: library
Vowel count: 2

Word: harbor
Vowel count: 2

Word: violin
Vowel count: 3

Word: meadow
Vowel count:
```
Expected: **3**

**252.** _caesar_

```
Plain: pencil
Shifted by three: shqflo

Plain: meadow
Shifted by three: phdgrz

Plain: garden
Shifted by three: jdughq

Plain: biscuit
Shifted by three: elvfxlw

Plain: cabinet
Shifted by three: fdelqhw

Plain: harbor
Shifted by three: kdueru

Plain: falcon
Shifted by three: idofrq

Plain: trumpet
Shifted by three: wuxpshw

Plain: window
Shifted by three: zlqgrz

Plain: tunnel
Shifted by three: wxqqho

Plain: candle
Shifted by three: fdqgoh

Plain: kitchen
Shifted by three: nlwfkhq

Plain: basket
Shifted by three: edvnhw

Plain: thunder
Shifted by three: wkxqghu

Plain: orchard
Shifted by three: rufkdug

Plain: blanket
Shifted by three: eodqnhw

Plain: dolphin
Shifted by three:
```
Expected: **grosklq**

**253.** _binary_

```
Decimal: 249
Binary: 11111001

Decimal: 254
Binary: 11111110

Decimal: 438
Binary: 110110110

Decimal: 226
Binary: 11100010

Decimal: 390
Binary: 110000110

Decimal: 488
Binary: 111101000

Decimal: 350
Binary: 101011110

Decimal: 163
Binary: 10100011

Decimal: 313
Binary: 100111001

Decimal: 141
Binary: 10001101

Decimal: 244
Binary: 11110100

Decimal: 205
Binary: 11001101

Decimal: 332
Binary: 101001100

Decimal: 462
Binary: 111001110

Decimal: 162
Binary: 10100010

Decimal: 11
Binary: 1011

Decimal: 296
Binary:
```
Expected: **100101000**

**254.** _reverse_

```
Word: trumpet
Reversed: tepmurt

Word: tunnel
Reversed: lennut

Word: harbor
Reversed: robrah

Word: thunder
Reversed: rednuht

Word: planet
Reversed: tenalp

Word: monster
Reversed: retsnom

Word: meadow
Reversed: wodaem

Word: basket
Reversed: teksab

Word: kitchen
Reversed: nehctik

Word: jungle
Reversed: elgnuj

Word: biscuit
Reversed: tiucsib

Word: cabinet
Reversed: tenibac

Word: marble
Reversed: elbram

Word: falcon
Reversed: noclaf

Word: window
Reversed: wodniw

Word: violin
Reversed: niloiv

Word: orchard
Reversed:
```
Expected: **drahcro**

**255.** _sort_

```
Numbers: 9, 30, 54, 58, 20, 68
Sorted: 9, 20, 30, 54, 58, 68

Numbers: 77, 35, 19, 90, 82, 51
Sorted: 19, 35, 51, 77, 82, 90

Numbers: 61, 75, 73, 24, 79, 17
Sorted: 17, 24, 61, 73, 75, 79

Numbers: 69, 40, 89, 41, 53, 91
Sorted: 40, 41, 53, 69, 89, 91

Numbers: 45, 15, 32, 24, 49, 7
Sorted: 7, 15, 24, 32, 45, 49

Numbers: 2, 77, 45, 66, 23, 30
Sorted: 2, 23, 30, 45, 66, 77

Numbers: 44, 82, 5, 59, 12, 25
Sorted: 5, 12, 25, 44, 59, 82

Numbers: 59, 39, 22, 14, 18, 4
Sorted: 4, 14, 18, 22, 39, 59

Numbers: 23, 46, 54, 59, 10, 31
Sorted: 10, 23, 31, 46, 54, 59

Numbers: 58, 87, 20, 2, 17, 78
Sorted: 2, 17, 20, 58, 78, 87

Numbers: 47, 28, 67, 62, 15, 25
Sorted: 15, 25, 28, 47, 62, 67

Numbers: 71, 77, 21, 52, 37, 12
Sorted: 12, 21, 37, 52, 71, 77

Numbers: 81, 12, 34, 54, 97, 42
Sorted: 12, 34, 42, 54, 81, 97

Numbers: 57, 70, 12, 22, 42, 94
Sorted: 12, 22, 42, 57, 70, 94

Numbers: 83, 28, 55, 70, 66, 40
Sorted: 28, 40, 55, 66, 70, 83

Numbers: 62, 20, 7, 15, 65, 34
Sorted: 7, 15, 20, 34, 62, 65

Numbers: 93, 86, 92, 24, 9, 54
Sorted:
```
Expected: **9, 24, 54, 86, 92, 93**

**256.** _add4_

```
Sum: 1096 + 9829
Result: 10925

Sum: 5573 + 1998
Result: 7571

Sum: 7699 + 3375
Result: 11074

Sum: 5923 + 2701
Result: 8624

Sum: 5974 + 6658
Result: 12632

Sum: 1546 + 3261
Result: 4807

Sum: 4077 + 7830
Result: 11907

Sum: 3644 + 4238
Result: 7882

Sum: 9245 + 3784
Result: 13029

Sum: 9047 + 3854
Result: 12901

Sum: 4287 + 1828
Result: 6115

Sum: 3264 + 5964
Result: 9228

Sum: 1591 + 5780
Result: 7371

Sum: 9203 + 3556
Result: 12759

Sum: 7275 + 5536
Result: 12811

Sum: 8121 + 1007
Result: 9128

Sum: 1479 + 8247
Result:
```
Expected: **9726**

**257.** _vowels_

```
Word: harbor
Vowel count: 2

Word: falcon
Vowel count: 2

Word: trumpet
Vowel count: 2

Word: island
Vowel count: 2

Word: volcano
Vowel count: 3

Word: biscuit
Vowel count: 3

Word: pirate
Vowel count: 3

Word: thunder
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: blanket
Vowel count: 2

Word: pencil
Vowel count: 2

Word: meadow
Vowel count: 3

Word: monster
Vowel count: 2

Word: cabinet
Vowel count: 3

Word: violin
Vowel count: 3

Word: basket
Vowel count: 2

Word: window
Vowel count:
```
Expected: **2**

**258.** _caesar_

```
Plain: kitchen
Shifted by three: nlwfkhq

Plain: rocket
Shifted by three: urfnhw

Plain: meadow
Shifted by three: phdgrz

Plain: window
Shifted by three: zlqgrz

Plain: silver
Shifted by three: vloyhu

Plain: pirate
Shifted by three: sludwh

Plain: cabinet
Shifted by three: fdelqhw

Plain: garden
Shifted by three: jdughq

Plain: candle
Shifted by three: fdqgoh

Plain: blanket
Shifted by three: eodqnhw

Plain: volcano
Shifted by three: yrofdqr

Plain: trumpet
Shifted by three: wuxpshw

Plain: dolphin
Shifted by three: grosklq

Plain: pencil
Shifted by three: shqflo

Plain: compass
Shifted by three: frpsdvv

Plain: jungle
Shifted by three: mxqjoh

Plain: library
Shifted by three:
```
Expected: **oleudub**

**259.** _binary_

```
Decimal: 161
Binary: 10100001

Decimal: 110
Binary: 1101110

Decimal: 368
Binary: 101110000

Decimal: 141
Binary: 10001101

Decimal: 249
Binary: 11111001

Decimal: 209
Binary: 11010001

Decimal: 410
Binary: 110011010

Decimal: 428
Binary: 110101100

Decimal: 272
Binary: 100010000

Decimal: 427
Binary: 110101011

Decimal: 393
Binary: 110001001

Decimal: 295
Binary: 100100111

Decimal: 471
Binary: 111010111

Decimal: 467
Binary: 111010011

Decimal: 33
Binary: 100001

Decimal: 239
Binary: 11101111

Decimal: 24
Binary:
```
Expected: **11000**

**260.** _reverse_

```
Word: island
Reversed: dnalsi

Word: candle
Reversed: eldnac

Word: jungle
Reversed: elgnuj

Word: harbor
Reversed: robrah

Word: volcano
Reversed: onaclov

Word: lantern
Reversed: nretnal

Word: marble
Reversed: elbram

Word: falcon
Reversed: noclaf

Word: planet
Reversed: tenalp

Word: violin
Reversed: niloiv

Word: pirate
Reversed: etarip

Word: garden
Reversed: nedrag

Word: window
Reversed: wodniw

Word: monster
Reversed: retsnom

Word: kitchen
Reversed: nehctik

Word: basket
Reversed: teksab

Word: blanket
Reversed:
```
Expected: **teknalb**

**261.** _sort_

```
Numbers: 40, 75, 68, 64, 10, 81
Sorted: 10, 40, 64, 68, 75, 81

Numbers: 37, 70, 30, 89, 34, 6
Sorted: 6, 30, 34, 37, 70, 89

Numbers: 48, 70, 42, 28, 49, 76
Sorted: 28, 42, 48, 49, 70, 76

Numbers: 57, 14, 3, 71, 46, 82
Sorted: 3, 14, 46, 57, 71, 82

Numbers: 76, 49, 15, 58, 29, 21
Sorted: 15, 21, 29, 49, 58, 76

Numbers: 79, 27, 58, 2, 38, 84
Sorted: 2, 27, 38, 58, 79, 84

Numbers: 52, 67, 26, 56, 74, 30
Sorted: 26, 30, 52, 56, 67, 74

Numbers: 16, 44, 92, 11, 7, 91
Sorted: 7, 11, 16, 44, 91, 92

Numbers: 64, 54, 98, 69, 90, 40
Sorted: 40, 54, 64, 69, 90, 98

Numbers: 64, 65, 59, 34, 33, 27
Sorted: 27, 33, 34, 59, 64, 65

Numbers: 4, 76, 77, 24, 7, 29
Sorted: 4, 7, 24, 29, 76, 77

Numbers: 35, 7, 19, 80, 40, 39
Sorted: 7, 19, 35, 39, 40, 80

Numbers: 59, 24, 74, 64, 43, 49
Sorted: 24, 43, 49, 59, 64, 74

Numbers: 75, 36, 20, 1, 10, 41
Sorted: 1, 10, 20, 36, 41, 75

Numbers: 37, 3, 9, 98, 45, 62
Sorted: 3, 9, 37, 45, 62, 98

Numbers: 55, 48, 91, 4, 29, 41
Sorted: 4, 29, 41, 48, 55, 91

Numbers: 78, 41, 10, 69, 13, 62
Sorted:
```
Expected: **10, 13, 41, 62, 69, 78**

**262.** _add4_

```
Sum: 7633 + 4925
Result: 12558

Sum: 5692 + 8886
Result: 14578

Sum: 6388 + 7208
Result: 13596

Sum: 6699 + 1105
Result: 7804

Sum: 2987 + 7437
Result: 10424

Sum: 2170 + 6835
Result: 9005

Sum: 7164 + 7909
Result: 15073

Sum: 7727 + 9798
Result: 17525

Sum: 8957 + 8952
Result: 17909

Sum: 8941 + 8549
Result: 17490

Sum: 7522 + 1205
Result: 8727

Sum: 6887 + 5468
Result: 12355

Sum: 7923 + 8693
Result: 16616

Sum: 8741 + 5108
Result: 13849

Sum: 7397 + 1087
Result: 8484

Sum: 7755 + 3323
Result: 11078

Sum: 9705 + 8189
Result:
```
Expected: **17894**

**263.** _vowels_

```
Word: candle
Vowel count: 2

Word: tunnel
Vowel count: 2

Word: monster
Vowel count: 2

Word: thunder
Vowel count: 2

Word: trumpet
Vowel count: 2

Word: cabinet
Vowel count: 3

Word: biscuit
Vowel count: 3

Word: falcon
Vowel count: 2

Word: pirate
Vowel count: 3

Word: island
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: violin
Vowel count: 3

Word: jungle
Vowel count: 2

Word: planet
Vowel count: 2

Word: garden
Vowel count: 2

Word: kitchen
Vowel count: 2

Word: rocket
Vowel count:
```
Expected: **2**

**264.** _caesar_

```
Plain: silver
Shifted by three: vloyhu

Plain: compass
Shifted by three: frpsdvv

Plain: planet
Shifted by three: sodqhw

Plain: meadow
Shifted by three: phdgrz

Plain: marble
Shifted by three: pdueoh

Plain: dolphin
Shifted by three: grosklq

Plain: rocket
Shifted by three: urfnhw

Plain: jungle
Shifted by three: mxqjoh

Plain: violin
Shifted by three: ylrolq

Plain: thunder
Shifted by three: wkxqghu

Plain: trumpet
Shifted by three: wuxpshw

Plain: harbor
Shifted by three: kdueru

Plain: island
Shifted by three: lvodqg

Plain: falcon
Shifted by three: idofrq

Plain: orchard
Shifted by three: rufkdug

Plain: monster
Shifted by three: prqvwhu

Plain: pirate
Shifted by three:
```
Expected: **sludwh**

**265.** _binary_

```
Decimal: 257
Binary: 100000001

Decimal: 378
Binary: 101111010

Decimal: 440
Binary: 110111000

Decimal: 327
Binary: 101000111

Decimal: 53
Binary: 110101

Decimal: 238
Binary: 11101110

Decimal: 9
Binary: 1001

Decimal: 348
Binary: 101011100

Decimal: 110
Binary: 1101110

Decimal: 312
Binary: 100111000

Decimal: 28
Binary: 11100

Decimal: 174
Binary: 10101110

Decimal: 362
Binary: 101101010

Decimal: 468
Binary: 111010100

Decimal: 300
Binary: 100101100

Decimal: 344
Binary: 101011000

Decimal: 178
Binary:
```
Expected: **10110010**

**266.** _reverse_

```
Word: blanket
Reversed: teknalb

Word: meadow
Reversed: wodaem

Word: island
Reversed: dnalsi

Word: cabinet
Reversed: tenibac

Word: trumpet
Reversed: tepmurt

Word: planet
Reversed: tenalp

Word: basket
Reversed: teksab

Word: compass
Reversed: ssapmoc

Word: rocket
Reversed: tekcor

Word: pirate
Reversed: etarip

Word: volcano
Reversed: onaclov

Word: tunnel
Reversed: lennut

Word: silver
Reversed: revlis

Word: lantern
Reversed: nretnal

Word: jungle
Reversed: elgnuj

Word: orchard
Reversed: drahcro

Word: window
Reversed:
```
Expected: **wodniw**

**267.** _sort_

```
Numbers: 56, 86, 32, 70, 83, 49
Sorted: 32, 49, 56, 70, 83, 86

Numbers: 30, 8, 59, 11, 15, 91
Sorted: 8, 11, 15, 30, 59, 91

Numbers: 49, 76, 90, 60, 58, 21
Sorted: 21, 49, 58, 60, 76, 90

Numbers: 29, 62, 92, 56, 90, 44
Sorted: 29, 44, 56, 62, 90, 92

Numbers: 28, 94, 37, 4, 16, 22
Sorted: 4, 16, 22, 28, 37, 94

Numbers: 2, 1, 8, 68, 58, 33
Sorted: 1, 2, 8, 33, 58, 68

Numbers: 66, 3, 87, 50, 65, 90
Sorted: 3, 50, 65, 66, 87, 90

Numbers: 3, 43, 10, 58, 8, 7
Sorted: 3, 7, 8, 10, 43, 58

Numbers: 9, 65, 45, 64, 27, 22
Sorted: 9, 22, 27, 45, 64, 65

Numbers: 9, 49, 76, 89, 57, 70
Sorted: 9, 49, 57, 70, 76, 89

Numbers: 43, 7, 70, 97, 47, 25
Sorted: 7, 25, 43, 47, 70, 97

Numbers: 18, 26, 36, 52, 25, 16
Sorted: 16, 18, 25, 26, 36, 52

Numbers: 28, 93, 83, 76, 50, 19
Sorted: 19, 28, 50, 76, 83, 93

Numbers: 74, 93, 45, 69, 36, 13
Sorted: 13, 36, 45, 69, 74, 93

Numbers: 63, 3, 15, 9, 65, 85
Sorted: 3, 9, 15, 63, 65, 85

Numbers: 73, 45, 83, 14, 30, 86
Sorted: 14, 30, 45, 73, 83, 86

Numbers: 47, 28, 80, 76, 18, 6
Sorted:
```
Expected: **6, 18, 28, 47, 76, 80**

**268.** _add4_

```
Sum: 8446 + 3034
Result: 11480

Sum: 4154 + 1960
Result: 6114

Sum: 7143 + 9070
Result: 16213

Sum: 1776 + 4598
Result: 6374

Sum: 3504 + 3881
Result: 7385

Sum: 3427 + 3411
Result: 6838

Sum: 9569 + 1143
Result: 10712

Sum: 5722 + 5675
Result: 11397

Sum: 1821 + 5553
Result: 7374

Sum: 8242 + 4380
Result: 12622

Sum: 8137 + 8544
Result: 16681

Sum: 7298 + 2223
Result: 9521

Sum: 2674 + 8618
Result: 11292

Sum: 3551 + 6285
Result: 9836

Sum: 6265 + 2796
Result: 9061

Sum: 8345 + 2298
Result: 10643

Sum: 1365 + 9930
Result:
```
Expected: **11295**

**269.** _vowels_

```
Word: monster
Vowel count: 2

Word: planet
Vowel count: 2

Word: silver
Vowel count: 2

Word: orchard
Vowel count: 2

Word: harbor
Vowel count: 2

Word: violin
Vowel count: 3

Word: jungle
Vowel count: 2

Word: falcon
Vowel count: 2

Word: window
Vowel count: 2

Word: volcano
Vowel count: 3

Word: pencil
Vowel count: 2

Word: garden
Vowel count: 2

Word: island
Vowel count: 2

Word: basket
Vowel count: 2

Word: meadow
Vowel count: 3

Word: biscuit
Vowel count: 3

Word: candle
Vowel count:
```
Expected: **2**

**270.** _caesar_

```
Plain: thunder
Shifted by three: wkxqghu

Plain: monster
Shifted by three: prqvwhu

Plain: pencil
Shifted by three: shqflo

Plain: marble
Shifted by three: pdueoh

Plain: kitchen
Shifted by three: nlwfkhq

Plain: island
Shifted by three: lvodqg

Plain: lantern
Shifted by three: odqwhuq

Plain: harbor
Shifted by three: kdueru

Plain: library
Shifted by three: oleudub

Plain: planet
Shifted by three: sodqhw

Plain: window
Shifted by three: zlqgrz

Plain: trumpet
Shifted by three: wuxpshw

Plain: blanket
Shifted by three: eodqnhw

Plain: compass
Shifted by three: frpsdvv

Plain: meadow
Shifted by three: phdgrz

Plain: orchard
Shifted by three: rufkdug

Plain: jungle
Shifted by three:
```
Expected: **mxqjoh**

**271.** _binary_

```
Decimal: 463
Binary: 111001111

Decimal: 489
Binary: 111101001

Decimal: 57
Binary: 111001

Decimal: 18
Binary: 10010

Decimal: 410
Binary: 110011010

Decimal: 236
Binary: 11101100

Decimal: 370
Binary: 101110010

Decimal: 336
Binary: 101010000

Decimal: 382
Binary: 101111110

Decimal: 165
Binary: 10100101

Decimal: 158
Binary: 10011110

Decimal: 187
Binary: 10111011

Decimal: 430
Binary: 110101110

Decimal: 330
Binary: 101001010

Decimal: 10
Binary: 1010

Decimal: 33
Binary: 100001

Decimal: 191
Binary:
```
Expected: **10111111**

**272.** _reverse_

```
Word: falcon
Reversed: noclaf

Word: compass
Reversed: ssapmoc

Word: rocket
Reversed: tekcor

Word: basket
Reversed: teksab

Word: library
Reversed: yrarbil

Word: pencil
Reversed: licnep

Word: biscuit
Reversed: tiucsib

Word: planet
Reversed: tenalp

Word: volcano
Reversed: onaclov

Word: trumpet
Reversed: tepmurt

Word: candle
Reversed: eldnac

Word: harbor
Reversed: robrah

Word: orchard
Reversed: drahcro

Word: kitchen
Reversed: nehctik

Word: jungle
Reversed: elgnuj

Word: monster
Reversed: retsnom

Word: window
Reversed:
```
Expected: **wodniw**

**273.** _sort_

```
Numbers: 7, 66, 41, 81, 67, 14
Sorted: 7, 14, 41, 66, 67, 81

Numbers: 39, 30, 62, 9, 70, 59
Sorted: 9, 30, 39, 59, 62, 70

Numbers: 79, 86, 73, 80, 26, 38
Sorted: 26, 38, 73, 79, 80, 86

Numbers: 39, 26, 27, 33, 93, 29
Sorted: 26, 27, 29, 33, 39, 93

Numbers: 8, 52, 26, 18, 36, 29
Sorted: 8, 18, 26, 29, 36, 52

Numbers: 91, 76, 25, 42, 90, 49
Sorted: 25, 42, 49, 76, 90, 91

Numbers: 65, 14, 25, 97, 85, 79
Sorted: 14, 25, 65, 79, 85, 97

Numbers: 86, 8, 59, 80, 34, 47
Sorted: 8, 34, 47, 59, 80, 86

Numbers: 94, 81, 79, 44, 68, 66
Sorted: 44, 66, 68, 79, 81, 94

Numbers: 63, 60, 38, 43, 22, 73
Sorted: 22, 38, 43, 60, 63, 73

Numbers: 76, 35, 53, 61, 95, 69
Sorted: 35, 53, 61, 69, 76, 95

Numbers: 59, 17, 86, 5, 31, 51
Sorted: 5, 17, 31, 51, 59, 86

Numbers: 7, 46, 17, 60, 32, 63
Sorted: 7, 17, 32, 46, 60, 63

Numbers: 60, 77, 31, 16, 72, 45
Sorted: 16, 31, 45, 60, 72, 77

Numbers: 18, 7, 29, 79, 1, 93
Sorted: 1, 7, 18, 29, 79, 93

Numbers: 46, 30, 72, 90, 98, 3
Sorted: 3, 30, 46, 72, 90, 98

Numbers: 38, 3, 82, 92, 23, 31
Sorted:
```
Expected: **3, 23, 31, 38, 82, 92**

**274.** _add4_

```
Sum: 8242 + 6560
Result: 14802

Sum: 9186 + 4440
Result: 13626

Sum: 1544 + 4800
Result: 6344

Sum: 6917 + 3918
Result: 10835

Sum: 6647 + 1059
Result: 7706

Sum: 4151 + 6959
Result: 11110

Sum: 9215 + 2709
Result: 11924

Sum: 2209 + 7826
Result: 10035

Sum: 6393 + 7333
Result: 13726

Sum: 5734 + 9950
Result: 15684

Sum: 1448 + 9502
Result: 10950

Sum: 5267 + 5721
Result: 10988

Sum: 2505 + 7562
Result: 10067

Sum: 6670 + 7205
Result: 13875

Sum: 7247 + 6812
Result: 14059

Sum: 5087 + 9990
Result: 15077

Sum: 3688 + 3198
Result:
```
Expected: **6886**

**275.** _vowels_

```
Word: window
Vowel count: 2

Word: island
Vowel count: 2

Word: harbor
Vowel count: 2

Word: basket
Vowel count: 2

Word: pencil
Vowel count: 2

Word: falcon
Vowel count: 2

Word: trumpet
Vowel count: 2

Word: compass
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: violin
Vowel count: 3

Word: biscuit
Vowel count: 3

Word: blanket
Vowel count: 2

Word: tunnel
Vowel count: 2

Word: cabinet
Vowel count: 3

Word: planet
Vowel count: 2

Word: kitchen
Vowel count: 2

Word: rocket
Vowel count:
```
Expected: **2**

**276.** _caesar_

```
Plain: garden
Shifted by three: jdughq

Plain: blanket
Shifted by three: eodqnhw

Plain: jungle
Shifted by three: mxqjoh

Plain: cabinet
Shifted by three: fdelqhw

Plain: library
Shifted by three: oleudub

Plain: orchard
Shifted by three: rufkdug

Plain: candle
Shifted by three: fdqgoh

Plain: tunnel
Shifted by three: wxqqho

Plain: pencil
Shifted by three: shqflo

Plain: compass
Shifted by three: frpsdvv

Plain: dolphin
Shifted by three: grosklq

Plain: thunder
Shifted by three: wkxqghu

Plain: rocket
Shifted by three: urfnhw

Plain: falcon
Shifted by three: idofrq

Plain: biscuit
Shifted by three: elvfxlw

Plain: harbor
Shifted by three: kdueru

Plain: kitchen
Shifted by three:
```
Expected: **nlwfkhq**

**277.** _binary_

```
Decimal: 474
Binary: 111011010

Decimal: 258
Binary: 100000010

Decimal: 64
Binary: 1000000

Decimal: 173
Binary: 10101101

Decimal: 130
Binary: 10000010

Decimal: 67
Binary: 1000011

Decimal: 432
Binary: 110110000

Decimal: 316
Binary: 100111100

Decimal: 108
Binary: 1101100

Decimal: 347
Binary: 101011011

Decimal: 353
Binary: 101100001

Decimal: 412
Binary: 110011100

Decimal: 296
Binary: 100101000

Decimal: 75
Binary: 1001011

Decimal: 264
Binary: 100001000

Decimal: 355
Binary: 101100011

Decimal: 376
Binary:
```
Expected: **101111000**

**278.** _reverse_

```
Word: silver
Reversed: revlis

Word: meadow
Reversed: wodaem

Word: candle
Reversed: eldnac

Word: blanket
Reversed: teknalb

Word: marble
Reversed: elbram

Word: harbor
Reversed: robrah

Word: jungle
Reversed: elgnuj

Word: compass
Reversed: ssapmoc

Word: library
Reversed: yrarbil

Word: thunder
Reversed: rednuht

Word: window
Reversed: wodniw

Word: planet
Reversed: tenalp

Word: pencil
Reversed: licnep

Word: trumpet
Reversed: tepmurt

Word: orchard
Reversed: drahcro

Word: falcon
Reversed: noclaf

Word: monster
Reversed:
```
Expected: **retsnom**

**279.** _sort_

```
Numbers: 23, 65, 27, 46, 83, 15
Sorted: 15, 23, 27, 46, 65, 83

Numbers: 41, 89, 21, 8, 72, 84
Sorted: 8, 21, 41, 72, 84, 89

Numbers: 82, 39, 90, 2, 9, 41
Sorted: 2, 9, 39, 41, 82, 90

Numbers: 23, 46, 77, 70, 22, 31
Sorted: 22, 23, 31, 46, 70, 77

Numbers: 42, 24, 5, 68, 72, 57
Sorted: 5, 24, 42, 57, 68, 72

Numbers: 6, 89, 56, 16, 63, 33
Sorted: 6, 16, 33, 56, 63, 89

Numbers: 10, 15, 14, 18, 39, 69
Sorted: 10, 14, 15, 18, 39, 69

Numbers: 17, 36, 89, 93, 9, 91
Sorted: 9, 17, 36, 89, 91, 93

Numbers: 79, 62, 80, 51, 89, 6
Sorted: 6, 51, 62, 79, 80, 89

Numbers: 33, 56, 94, 18, 11, 15
Sorted: 11, 15, 18, 33, 56, 94

Numbers: 34, 22, 20, 75, 27, 92
Sorted: 20, 22, 27, 34, 75, 92

Numbers: 66, 30, 75, 84, 64, 18
Sorted: 18, 30, 64, 66, 75, 84

Numbers: 3, 97, 1, 92, 48, 54
Sorted: 1, 3, 48, 54, 92, 97

Numbers: 38, 32, 62, 79, 28, 3
Sorted: 3, 28, 32, 38, 62, 79

Numbers: 63, 93, 98, 36, 92, 66
Sorted: 36, 63, 66, 92, 93, 98

Numbers: 65, 9, 55, 30, 19, 35
Sorted: 9, 19, 30, 35, 55, 65

Numbers: 37, 67, 12, 83, 64, 26
Sorted:
```
Expected: **12, 26, 37, 64, 67, 83**

**280.** _add4_

```
Sum: 9229 + 6980
Result: 16209

Sum: 2213 + 7045
Result: 9258

Sum: 1727 + 8622
Result: 10349

Sum: 5293 + 9890
Result: 15183

Sum: 7260 + 7835
Result: 15095

Sum: 2783 + 5591
Result: 8374

Sum: 6121 + 3958
Result: 10079

Sum: 2778 + 7014
Result: 9792

Sum: 6492 + 7421
Result: 13913

Sum: 9674 + 9416
Result: 19090

Sum: 3965 + 5311
Result: 9276

Sum: 4990 + 1899
Result: 6889

Sum: 3089 + 8139
Result: 11228

Sum: 6926 + 2946
Result: 9872

Sum: 8588 + 2580
Result: 11168

Sum: 3695 + 8924
Result: 12619

Sum: 1593 + 3286
Result:
```
Expected: **4879**

**281.** _vowels_

```
Word: pencil
Vowel count: 2

Word: cabinet
Vowel count: 3

Word: kitchen
Vowel count: 2

Word: volcano
Vowel count: 3

Word: basket
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: window
Vowel count: 2

Word: pirate
Vowel count: 3

Word: blanket
Vowel count: 2

Word: thunder
Vowel count: 2

Word: compass
Vowel count: 2

Word: meadow
Vowel count: 3

Word: falcon
Vowel count: 2

Word: island
Vowel count: 2

Word: rocket
Vowel count: 2

Word: garden
Vowel count: 2

Word: biscuit
Vowel count:
```
Expected: **3**

**282.** _caesar_

```
Plain: pencil
Shifted by three: shqflo

Plain: falcon
Shifted by three: idofrq

Plain: compass
Shifted by three: frpsdvv

Plain: window
Shifted by three: zlqgrz

Plain: violin
Shifted by three: ylrolq

Plain: basket
Shifted by three: edvnhw

Plain: biscuit
Shifted by three: elvfxlw

Plain: jungle
Shifted by three: mxqjoh

Plain: harbor
Shifted by three: kdueru

Plain: lantern
Shifted by three: odqwhuq

Plain: volcano
Shifted by three: yrofdqr

Plain: cabinet
Shifted by three: fdelqhw

Plain: kitchen
Shifted by three: nlwfkhq

Plain: garden
Shifted by three: jdughq

Plain: silver
Shifted by three: vloyhu

Plain: pirate
Shifted by three: sludwh

Plain: candle
Shifted by three:
```
Expected: **fdqgoh**

**283.** _binary_

```
Decimal: 23
Binary: 10111

Decimal: 332
Binary: 101001100

Decimal: 29
Binary: 11101

Decimal: 372
Binary: 101110100

Decimal: 424
Binary: 110101000

Decimal: 257
Binary: 100000001

Decimal: 175
Binary: 10101111

Decimal: 401
Binary: 110010001

Decimal: 431
Binary: 110101111

Decimal: 160
Binary: 10100000

Decimal: 475
Binary: 111011011

Decimal: 429
Binary: 110101101

Decimal: 368
Binary: 101110000

Decimal: 286
Binary: 100011110

Decimal: 87
Binary: 1010111

Decimal: 225
Binary: 11100001

Decimal: 317
Binary:
```
Expected: **100111101**

**284.** _reverse_

```
Word: cabinet
Reversed: tenibac

Word: orchard
Reversed: drahcro

Word: jungle
Reversed: elgnuj

Word: silver
Reversed: revlis

Word: compass
Reversed: ssapmoc

Word: rocket
Reversed: tekcor

Word: biscuit
Reversed: tiucsib

Word: dolphin
Reversed: nihplod

Word: lantern
Reversed: nretnal

Word: harbor
Reversed: robrah

Word: pencil
Reversed: licnep

Word: window
Reversed: wodniw

Word: island
Reversed: dnalsi

Word: garden
Reversed: nedrag

Word: candle
Reversed: eldnac

Word: meadow
Reversed: wodaem

Word: planet
Reversed:
```
Expected: **tenalp**

**285.** _sort_

```
Numbers: 40, 75, 81, 29, 62, 28
Sorted: 28, 29, 40, 62, 75, 81

Numbers: 43, 68, 49, 77, 85, 52
Sorted: 43, 49, 52, 68, 77, 85

Numbers: 75, 69, 82, 62, 93, 9
Sorted: 9, 62, 69, 75, 82, 93

Numbers: 80, 56, 50, 64, 74, 26
Sorted: 26, 50, 56, 64, 74, 80

Numbers: 15, 91, 7, 84, 17, 72
Sorted: 7, 15, 17, 72, 84, 91

Numbers: 29, 26, 14, 51, 53, 16
Sorted: 14, 16, 26, 29, 51, 53

Numbers: 23, 33, 10, 85, 86, 27
Sorted: 10, 23, 27, 33, 85, 86

Numbers: 27, 28, 72, 29, 11, 39
Sorted: 11, 27, 28, 29, 39, 72

Numbers: 94, 80, 8, 16, 93, 74
Sorted: 8, 16, 74, 80, 93, 94

Numbers: 34, 76, 18, 75, 71, 29
Sorted: 18, 29, 34, 71, 75, 76

Numbers: 46, 21, 94, 49, 93, 70
Sorted: 21, 46, 49, 70, 93, 94

Numbers: 12, 2, 69, 56, 57, 59
Sorted: 2, 12, 56, 57, 59, 69

Numbers: 96, 72, 18, 69, 90, 56
Sorted: 18, 56, 69, 72, 90, 96

Numbers: 43, 36, 88, 61, 11, 52
Sorted: 11, 36, 43, 52, 61, 88

Numbers: 14, 49, 68, 6, 54, 41
Sorted: 6, 14, 41, 49, 54, 68

Numbers: 54, 37, 75, 41, 73, 30
Sorted: 30, 37, 41, 54, 73, 75

Numbers: 28, 46, 13, 92, 33, 3
Sorted:
```
Expected: **3, 13, 28, 33, 46, 92**

**286.** _add4_

```
Sum: 9247 + 7459
Result: 16706

Sum: 7404 + 8074
Result: 15478

Sum: 8119 + 5334
Result: 13453

Sum: 9050 + 3347
Result: 12397

Sum: 2344 + 3165
Result: 5509

Sum: 9132 + 7267
Result: 16399

Sum: 4741 + 7609
Result: 12350

Sum: 1332 + 2538
Result: 3870

Sum: 5100 + 8052
Result: 13152

Sum: 5542 + 5312
Result: 10854

Sum: 9272 + 9762
Result: 19034

Sum: 3345 + 5716
Result: 9061

Sum: 9606 + 8214
Result: 17820

Sum: 5931 + 3217
Result: 9148

Sum: 1004 + 8456
Result: 9460

Sum: 5713 + 9622
Result: 15335

Sum: 5558 + 7957
Result:
```
Expected: **13515**

**287.** _vowels_

```
Word: meadow
Vowel count: 3

Word: pirate
Vowel count: 3

Word: garden
Vowel count: 2

Word: orchard
Vowel count: 2

Word: cabinet
Vowel count: 3

Word: lantern
Vowel count: 2

Word: rocket
Vowel count: 2

Word: marble
Vowel count: 2

Word: jungle
Vowel count: 2

Word: dolphin
Vowel count: 2

Word: compass
Vowel count: 2

Word: planet
Vowel count: 2

Word: silver
Vowel count: 2

Word: violin
Vowel count: 3

Word: window
Vowel count: 2

Word: monster
Vowel count: 2

Word: trumpet
Vowel count:
```
Expected: **2**

**288.** _caesar_

```
Plain: planet
Shifted by three: sodqhw

Plain: candle
Shifted by three: fdqgoh

Plain: library
Shifted by three: oleudub

Plain: rocket
Shifted by three: urfnhw

Plain: jungle
Shifted by three: mxqjoh

Plain: volcano
Shifted by three: yrofdqr

Plain: biscuit
Shifted by three: elvfxlw

Plain: silver
Shifted by three: vloyhu

Plain: orchard
Shifted by three: rufkdug

Plain: dolphin
Shifted by three: grosklq

Plain: meadow
Shifted by three: phdgrz

Plain: falcon
Shifted by three: idofrq

Plain: lantern
Shifted by three: odqwhuq

Plain: kitchen
Shifted by three: nlwfkhq

Plain: tunnel
Shifted by three: wxqqho

Plain: garden
Shifted by three: jdughq

Plain: pirate
Shifted by three:
```
Expected: **sludwh**

**289.** _binary_

```
Decimal: 450
Binary: 111000010

Decimal: 156
Binary: 10011100

Decimal: 304
Binary: 100110000

Decimal: 288
Binary: 100100000

Decimal: 231
Binary: 11100111

Decimal: 287
Binary: 100011111

Decimal: 273
Binary: 100010001

Decimal: 178
Binary: 10110010

Decimal: 143
Binary: 10001111

Decimal: 105
Binary: 1101001

Decimal: 210
Binary: 11010010

Decimal: 285
Binary: 100011101

Decimal: 189
Binary: 10111101

Decimal: 165
Binary: 10100101

Decimal: 235
Binary: 11101011

Decimal: 82
Binary: 1010010

Decimal: 79
Binary:
```
Expected: **1001111**

**290.** _reverse_

```
Word: marble
Reversed: elbram

Word: lantern
Reversed: nretnal

Word: trumpet
Reversed: tepmurt

Word: pencil
Reversed: licnep

Word: orchard
Reversed: drahcro

Word: meadow
Reversed: wodaem

Word: thunder
Reversed: rednuht

Word: garden
Reversed: nedrag

Word: tunnel
Reversed: lennut

Word: candle
Reversed: eldnac

Word: planet
Reversed: tenalp

Word: violin
Reversed: niloiv

Word: jungle
Reversed: elgnuj

Word: monster
Reversed: retsnom

Word: dolphin
Reversed: nihplod

Word: harbor
Reversed: robrah

Word: rocket
Reversed:
```
Expected: **tekcor**

**291.** _sort_

```
Numbers: 22, 69, 86, 92, 39, 45
Sorted: 22, 39, 45, 69, 86, 92

Numbers: 15, 9, 16, 38, 28, 86
Sorted: 9, 15, 16, 28, 38, 86

Numbers: 65, 15, 95, 79, 47, 94
Sorted: 15, 47, 65, 79, 94, 95

Numbers: 54, 50, 34, 49, 89, 64
Sorted: 34, 49, 50, 54, 64, 89

Numbers: 30, 21, 95, 42, 27, 84
Sorted: 21, 27, 30, 42, 84, 95

Numbers: 30, 18, 49, 29, 13, 98
Sorted: 13, 18, 29, 30, 49, 98

Numbers: 94, 35, 12, 11, 2, 15
Sorted: 2, 11, 12, 15, 35, 94

Numbers: 16, 96, 9, 30, 25, 74
Sorted: 9, 16, 25, 30, 74, 96

Numbers: 48, 9, 4, 25, 80, 85
Sorted: 4, 9, 25, 48, 80, 85

Numbers: 83, 41, 38, 82, 30, 61
Sorted: 30, 38, 41, 61, 82, 83

Numbers: 6, 40, 73, 77, 13, 43
Sorted: 6, 13, 40, 43, 73, 77

Numbers: 20, 52, 24, 33, 9, 43
Sorted: 9, 20, 24, 33, 43, 52

Numbers: 38, 76, 79, 55, 41, 12
Sorted: 12, 38, 41, 55, 76, 79

Numbers: 26, 65, 45, 76, 17, 36
Sorted: 17, 26, 36, 45, 65, 76

Numbers: 1, 43, 15, 68, 78, 65
Sorted: 1, 15, 43, 65, 68, 78

Numbers: 98, 13, 38, 31, 86, 37
Sorted: 13, 31, 37, 38, 86, 98

Numbers: 20, 29, 85, 71, 10, 15
Sorted:
```
Expected: **10, 15, 20, 29, 71, 85**

**292.** _add4_

```
Sum: 4589 + 7781
Result: 12370

Sum: 4842 + 3543
Result: 8385

Sum: 8619 + 2977
Result: 11596

Sum: 3875 + 9801
Result: 13676

Sum: 4521 + 5405
Result: 9926

Sum: 9863 + 9475
Result: 19338

Sum: 3377 + 9920
Result: 13297

Sum: 4853 + 4543
Result: 9396

Sum: 5131 + 3486
Result: 8617

Sum: 6410 + 8337
Result: 14747

Sum: 2176 + 9465
Result: 11641

Sum: 4699 + 7692
Result: 12391

Sum: 1038 + 1883
Result: 2921

Sum: 5861 + 5784
Result: 11645

Sum: 3585 + 6485
Result: 10070

Sum: 1388 + 6266
Result: 7654

Sum: 1829 + 2802
Result:
```
Expected: **4631**

**293.** _vowels_

```
Word: cabinet
Vowel count: 3

Word: falcon
Vowel count: 2

Word: marble
Vowel count: 2

Word: lantern
Vowel count: 2

Word: basket
Vowel count: 2

Word: meadow
Vowel count: 3

Word: island
Vowel count: 2

Word: violin
Vowel count: 3

Word: silver
Vowel count: 2

Word: thunder
Vowel count: 2

Word: garden
Vowel count: 2

Word: harbor
Vowel count: 2

Word: monster
Vowel count: 2

Word: pirate
Vowel count: 3

Word: orchard
Vowel count: 2

Word: window
Vowel count: 2

Word: dolphin
Vowel count:
```
Expected: **2**

**294.** _caesar_

```
Plain: candle
Shifted by three: fdqgoh

Plain: thunder
Shifted by three: wkxqghu

Plain: marble
Shifted by three: pdueoh

Plain: kitchen
Shifted by three: nlwfkhq

Plain: silver
Shifted by three: vloyhu

Plain: falcon
Shifted by three: idofrq

Plain: window
Shifted by three: zlqgrz

Plain: orchard
Shifted by three: rufkdug

Plain: jungle
Shifted by three: mxqjoh

Plain: compass
Shifted by three: frpsdvv

Plain: trumpet
Shifted by three: wuxpshw

Plain: violin
Shifted by three: ylrolq

Plain: monster
Shifted by three: prqvwhu

Plain: harbor
Shifted by three: kdueru

Plain: pirate
Shifted by three: sludwh

Plain: cabinet
Shifted by three: fdelqhw

Plain: dolphin
Shifted by three:
```
Expected: **grosklq**

**295.** _binary_

```
Decimal: 403
Binary: 110010011

Decimal: 416
Binary: 110100000

Decimal: 105
Binary: 1101001

Decimal: 379
Binary: 101111011

Decimal: 323
Binary: 101000011

Decimal: 372
Binary: 101110100

Decimal: 390
Binary: 110000110

Decimal: 404
Binary: 110010100

Decimal: 157
Binary: 10011101

Decimal: 291
Binary: 100100011

Decimal: 240
Binary: 11110000

Decimal: 369
Binary: 101110001

Decimal: 83
Binary: 1010011

Decimal: 410
Binary: 110011010

Decimal: 480
Binary: 111100000

Decimal: 167
Binary: 10100111

Decimal: 335
Binary:
```
Expected: **101001111**

**296.** _reverse_

```
Word: rocket
Reversed: tekcor

Word: island
Reversed: dnalsi

Word: pencil
Reversed: licnep

Word: compass
Reversed: ssapmoc

Word: falcon
Reversed: noclaf

Word: cabinet
Reversed: tenibac

Word: violin
Reversed: niloiv

Word: candle
Reversed: eldnac

Word: thunder
Reversed: rednuht

Word: blanket
Reversed: teknalb

Word: meadow
Reversed: wodaem

Word: monster
Reversed: retsnom

Word: planet
Reversed: tenalp

Word: garden
Reversed: nedrag

Word: window
Reversed: wodniw

Word: pirate
Reversed: etarip

Word: dolphin
Reversed:
```
Expected: **nihplod**

**297.** _sort_

```
Numbers: 25, 69, 43, 22, 54, 89
Sorted: 22, 25, 43, 54, 69, 89

Numbers: 12, 79, 37, 92, 51, 26
Sorted: 12, 26, 37, 51, 79, 92

Numbers: 76, 16, 1, 50, 36, 70
Sorted: 1, 16, 36, 50, 70, 76

Numbers: 28, 3, 62, 93, 94, 26
Sorted: 3, 26, 28, 62, 93, 94

Numbers: 76, 97, 40, 26, 10, 93
Sorted: 10, 26, 40, 76, 93, 97

Numbers: 67, 35, 2, 59, 73, 76
Sorted: 2, 35, 59, 67, 73, 76

Numbers: 7, 39, 67, 66, 28, 73
Sorted: 7, 28, 39, 66, 67, 73

Numbers: 7, 16, 37, 28, 64, 36
Sorted: 7, 16, 28, 36, 37, 64

Numbers: 18, 57, 36, 47, 64, 94
Sorted: 18, 36, 47, 57, 64, 94

Numbers: 31, 48, 77, 29, 24, 45
Sorted: 24, 29, 31, 45, 48, 77

Numbers: 14, 10, 82, 49, 76, 74
Sorted: 10, 14, 49, 74, 76, 82

Numbers: 55, 22, 81, 87, 9, 24
Sorted: 9, 22, 24, 55, 81, 87

Numbers: 59, 23, 51, 70, 87, 46
Sorted: 23, 46, 51, 59, 70, 87

Numbers: 43, 74, 8, 12, 45, 78
Sorted: 8, 12, 43, 45, 74, 78

Numbers: 13, 86, 4, 45, 84, 87
Sorted: 4, 13, 45, 84, 86, 87

Numbers: 89, 76, 10, 95, 42, 58
Sorted: 10, 42, 58, 76, 89, 95

Numbers: 62, 61, 54, 21, 9, 18
Sorted:
```
Expected: **9, 18, 21, 54, 61, 62**

**298.** _add4_

```
Sum: 1660 + 7417
Result: 9077

Sum: 4814 + 5060
Result: 9874

Sum: 5912 + 7954
Result: 13866

Sum: 6840 + 7897
Result: 14737

Sum: 6317 + 9997
Result: 16314

Sum: 8738 + 3290
Result: 12028

Sum: 5321 + 2591
Result: 7912

Sum: 9118 + 3482
Result: 12600

Sum: 9402 + 2316
Result: 11718

Sum: 2685 + 2564
Result: 5249

Sum: 1332 + 6205
Result: 7537

Sum: 6252 + 4053
Result: 10305

Sum: 7060 + 3559
Result: 10619

Sum: 4042 + 3355
Result: 7397

Sum: 8368 + 7640
Result: 16008

Sum: 2949 + 1820
Result: 4769

Sum: 8494 + 7891
Result:
```
Expected: **16385**

**299.** _vowels_

```
Word: biscuit
Vowel count: 3

Word: garden
Vowel count: 2

Word: tunnel
Vowel count: 2

Word: window
Vowel count: 2

Word: falcon
Vowel count: 2

Word: orchard
Vowel count: 2

Word: volcano
Vowel count: 3

Word: library
Vowel count: 2

Word: jungle
Vowel count: 2

Word: violin
Vowel count: 3

Word: thunder
Vowel count: 2

Word: island
Vowel count: 2

Word: planet
Vowel count: 2

Word: trumpet
Vowel count: 2

Word: blanket
Vowel count: 2

Word: marble
Vowel count: 2

Word: monster
Vowel count:
```
Expected: **2**

**300.** _caesar_

```
Plain: tunnel
Shifted by three: wxqqho

Plain: monster
Shifted by three: prqvwhu

Plain: garden
Shifted by three: jdughq

Plain: silver
Shifted by three: vloyhu

Plain: island
Shifted by three: lvodqg

Plain: marble
Shifted by three: pdueoh

Plain: cabinet
Shifted by three: fdelqhw

Plain: violin
Shifted by three: ylrolq

Plain: library
Shifted by three: oleudub

Plain: orchard
Shifted by three: rufkdug

Plain: pencil
Shifted by three: shqflo

Plain: falcon
Shifted by three: idofrq

Plain: planet
Shifted by three: sodqhw

Plain: kitchen
Shifted by three: nlwfkhq

Plain: biscuit
Shifted by three: elvfxlw

Plain: jungle
Shifted by three: mxqjoh

Plain: candle
Shifted by three:
```
Expected: **fdqgoh**
