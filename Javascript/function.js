// FUNCTION

// function greet(name,age){
//     return `my name is ${name} ,and age is ${age} `
// }
// console.log(greet("nijas",23))

// function greet(name,age){
//     return "My name is "+ name + " age is " +age
// }
// console.log(greet("nijas",23))


// calling to other variable
// function expression

// const abc = function(name,age){
//     return "My name is "+ name + " age is " +age
// }
// console.log(abc("nijas",23))

// Arrow function

// const abc= (name,age)=>"My name is "+ name + " age is " +age
// console.log(abc("nijas",23))

// Default parameter

// function abc(name="nijas"){
//     return `my name is ${name}`
// }
// console.log(abc())

// function add(a,b){
//     return a+b
// }

// function abc(...name){
//     return name.reduce((a,b)=>a*b)
// }
// console.log(abc(1,2,3,4,5))

// Anonymous function

// setTimeout (function(){
//     console.log("helo world in 5 second")
// }  ,5000)

// iife immediately invoked function expression

// (function(){
//     console.log("my name is nijas")
// })()

// (()=>{
//     console.log("nijas")
    
// })()

// Clousure Function

// function outer(){
//     let count=0
//     return function inner(){
//     count++;
//     console.log(count)
// }
    
// }
// const abc=outer()
// abc()
// abc()
// abc()
// abc()
// abc()

// Higher Order Function

    function applyoperation(a,b,operation){
        return operation(a,b)
    }
        const add=(x,y)=>x+y
        const multiply=(x,y)=>x*y

    console.log(applyoperation(3,4,add))
    console.log(applyoperation(3,4,multiply))




