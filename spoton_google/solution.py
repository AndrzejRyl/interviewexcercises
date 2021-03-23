
# Write a function that checks if a given number is a prime number
# in: 7
# out: true

import math


def is_prime(number):
    result = True

    if number == 1:
        return False

    for divider in range(2, int(math.sqrt(number)) + 1):
        if number / float(divider) - (number / divider) == 0:
            return False

    return result


print(is_prime(2))
print(is_prime(1))
print(is_prime(0))
print(is_prime(3))
print(is_prime(7))


# To jest drugie zadanie (googlowe) zrobione w Kotlinie
'''
import java.io.*;
import java.util.*;

// Find the shortest snippet in a long Document, that contains all words given as an input e.g:
// 
// Input:
// document = “Of I Have Really Nice Is Day My Life Is Wonder Full Of Wow Nice Harry Is People”
// Words that snipper should contain: “Nice”, “Is” “Of”
// 
// Output:
// Correct: “Of Wow Nice Harry Is”: length =  20
// Incorrect: “Of I Have Really Nice Is” :  length = 24

val words = listOf("Nice", "Is", "Of")

fun shortestSnippet(document: String): Int {
  val array = document.split(" ")
  
  //  Nice -> 4, 14
  //  Is -> 5, 9, 16
  //  of -> 0, 12
  // 12, 14, 16
  val indices = hashMapOf<String, MutableList<Int>>()
  
  array.forEachIndexed { index, word ->
    if (indices.containsKey(word)) {
      indices[word]?.add(index)
    } else {
      indices[word] = mutableListOf(index)
    }
  }
  
  var smallestIndexDiff = array.size
  var startIndex = 0
  var endIndex = array.size  - 1
  
  indices["Nice"]?.forEach { niceIndex ->
    indices["Is"]?.forEach { isIndex ->
      indices["Of"]?.forEach { ofIndex -> 
        val minIndex = listOf(niceIndex, isIndex, ofIndex).minOrNull() ?: niceIndex
        val maxIndex = listOf(niceIndex, isIndex, ofIndex).maxOrNull() ?: niceIndex
        
        if (maxIndex - minIndex < smallestIndexDiff) {
          smallestIndexDiff = maxIndex - minIndex
          startIndex = minIndex
          endIndex = maxIndex
        }
      }
    }
  }
  
  var startCharIndex = 0
  var endCharIndex = 0
  
  array.forEachIndexed { index, word ->
    if (index < startIndex) {
      startCharIndex += word.length + 1 // white space
    }
    if (index < endIndex) {
      endCharIndex += word.length + 1 // white space
    } else if (index == endIndex) {
      endCharIndex += word.length
    }
    
  }
  
  return endCharIndex - startCharIndex
}
  

fun main() {
  print(shortestSnippet("Of I Have Really Nice Is Day My Life Is Wonder Full Of Of Wow Nice Harry Is People"))
}
'''