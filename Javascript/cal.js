var display = document.getElementById("ww")
function displaynumber(value){
    display.value +=value;
}

function clearDisplay(){
    display.value="";

}
function calculatorResult(){
    try{
        display.value = eval(display.value);

    }catch{
        alert("invalid expression")
    }
}