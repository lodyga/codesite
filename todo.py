# word wrap for input/output

# if tests failed, result vs expected
# draw_grid preview should be a generated in frontend to be able to switch between actual data and ascii data ('1': '■',)
# multpile answers accepted: Sort Characters By Frequency; (result_ans in [expected_ans1, expected_ans2])
# Construct Binary Tree from Inorder and Postorder Traversal

# Task Scheduler C++ input list to vector, JS add queue
# Design Tweeter C++
# Find in Mountain Array
# Construct Binary Tree from Preorder and Inorder Traversal, in serialize c++ null is INT_MAX
# Priority Queue; Cannot use import statement outside a module, K Closest Points to Origin attach import only to pQ problems
# Binary Search Tree Iterator is class and binary tree problem
# add/remove tags privliges
# remove problem type, method name, argument names, comparison type fields or meaby not
# fix next slug # get_adjacent_slugs(problem, language)
# case ComparisonType.EXACT | "equal" | "exact":
#?? setup cursor with proper method name
# wrap build_binary_tree and other around bt methods
# code mode/browse mode
# user dashboard
# reverse search for order by, difficulty
# Edit/info/settings tab
# dev opts for update|delete
# search bar AND OR
# class + data type, Serialize and Deserialize Binary Tree 
# find_median_from_data_stream add comparison_type for "Answers within 10**-5 of the actual answer will be accepted"
# Merge Sorted Array, in-place method, 4 method arguments, answer should check only the first argument
# Course Schedule II, judge should accept equivalent topological sort answers
# Alien Dictionary print(Solution().alienOrder(["abc", "bcd", "cde"]) == "abcde" or "deabc" or) should accept different answers.
# Guess Number Higher or Lower
# preview, show more, also fix data display when types are now known, after all previews are fixed,  cheapest-flights-within-k-stops
# Remove Duplicates from Sorted Array: judge test solution and mutated input

"""
mutate input check + output check
String Compression

return type is list of linked lists
Split Linked List in Parts
{
    "problem_type": "linked_list", 
    "method_name": "toJestZle", 
    "parameters": [{"name": "head", "type": "linked_list"}], 
    "return_type": "linked_list", 
    "comparison_type": "equal"
}
[[[[1, 2, 3], 5]], [[1],[2],[3],[],[]]]
[[[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3]], [[1,2,3,4],[5,6,7],[8,9,10]]]


Linked List and Binary Tree in data input
Linked List in Binary Tree
{
"problem_type": ["linked_list", "binary_tree"], 
"method_name": "toJestZle", 
"parameters": [
{"name": "head", "type": "linked_list"}, 
{"name": "root", "type": "binary_tree"}], 
"return_type": "bool", 
"comparison_type": "equal"
}

maybe build graph from [[1,2,3],[0,2],[0,1,3],[0,2]] -> 0: {1, 2, 3}, ...

input like [1,[4,[6]]]  Flatten Nested List Iterator

Operations on Tree  problem type: [class, birany tree], and no preview
"""


"""
get_field(
old
{"data": [[[2, 7, 11, 15], 9], [0, 1]], "is_hidden": false, "explanation": ""}
{"data": [[[3, 2, 4], 6], [1, 2]], "is_hidden": false, "explanation": ""}
{"data": [[[3, 3], 6], [0, 1]], "is_hidden": false, "explanation": ""}


[
  {"data": {"inputs": [[2, 7, 11, 15], 9], "expected": [0, 1]}, "is_hidden": false, "explanation": "", "complexity": {"time": "O(n)", "space": "O(n)"}, "tags": {"dataStructure": ["hash map"], "algorithm": ["iteration"]}},
  {"data": {"inputs": [[3, 2, 4], 6], "expected": [1, 2]}, "is_hidden": false, "explanation": "", "complexity": {"time": "O(n)", "space": "O(n)"}, "tags": {"dataStructure": ["hash map"], "algorithm": ["iteration"]}}
]

{
   "data": {
      "input": [[3, 2, 4], 6],
      "output": [1, 2]
   },
   "is_hidden": false,
   "explanation": "",

   "complexity": {
      "time": "O(n)",
      "space": "O(n)"
   },
   "tags": {
      "dataStructure": [
         "hash map"
      ],
      "algorithm": [
         "iteration"
      ]
   }
}


{
   "data": {
      "operations": ["TimeMap", "set", "get", "get", "set", "get", "get"],
      "arguments": [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]],
      "expected": [null, null, "bar", "bar", null, "bar2", "bar2"]
   },
   "is_hidden": false,
   "explanation": "",

   "complexity": {
      "time": "O(n)",
      "space": "O(n)"
   },
   "tags": {
      "dataStructure": [
         "hash map"
      ],
      "algorithm": [
         "iteration"
      ]
   }
}


Preview:

{
    int: int
    chr: chr
    0 or "0"(water): "·"
    1 or "1"(land): "■"
    -1: "
}

┌───────────┐
│ ■ ■ · · · │
│ ■ ■ · · · │
│ · · ■ · · │
│ · · · ■ ■ │
└───────────┘

┌─────────────┐
│  1  3  5  7 │
│ 10 11 16 20 │
│ 23 30 34 60 │
└─────────────┘

┌─────────────┐
│ # # * . * . │
│ # # # * . . │
│ # # # . # . │
└─────────────┘



Test Cases:
[[[2, 7, 11, 15], 9], [0, 1]]
{"inputs": [[2, 7, 11, 15], 9], "expected": [0, 1]}
{"data": [[[2, 7, 11, 15], 9], [0, 1]]}
{"data": {"inputs": [[2, 7, 11, 15], 9], "expected": [0, 1]}}
{"data": {"inputs": [[2, 7, 11, 15], 9], "expected": [0, 1]}, "is_hidden": false, "explanation": ""}

# operations, arguments, expected 
{"data": [["TimeMap", "set", "get", "get", "set", "get", "get"], [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]], [null, null, "bar", "bar", null, "bar2", "bar2"]], "is_hidden": false, "explanation": ""}





metadata
{"problem_type": "binary_tree", "method_name": "invertTree", "parameters": [{"name": "root", "type": "binary_tree"}], "return_type": "binary_tree", "comparison_type": "equal"}

{
  "problem_type": "binary_tree", 
  "method_name": "invertTree",
  "parameters": [
    {
      "name": "root",
      "type": "binary_tree"
    }
  ],
  "return_type": "binary_tree",
  "comparison_type": "binar_tree_equal"
}


{
  "problem_type": "function", 
  "method_name": "twoSum",
  "parameters": [
    {
      "name": "nums",
      "type": "list[int]"
    },
    {
      "name": "target",
      "type": "int"
    }
  ],
  "return_type": "list[int]",
  "comparison_type": "deep_equal",
  "constraints": {
    "nums.length": [2, 10000]
  }
}


{
  "problem_type": "class",
  "class_name": "TimeMap",

  "constructor": {
    "parameters": []
  },

  "methods": [
    {
      "name": "set",
      "parameters": [
        {"name": "key", "type": "string"},
        {"name": "value", "type": "string"},
        {"name": "timestamp", "type": "int"}
      ],
      "return_type": "void"
    },
    {
      "name": "get",
      "parameters": [
        {"name": "key", "type": "string"},
        {"name": "timestamp", "type": "int"}
      ],
      "return_type": "string"
    }
  ]
}

"""


