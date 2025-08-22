// function load json
function loadData(stock) {
    d3.json(`/api/${stock}`, function(data){
        
        // data.forEach(element=>console.log(element));
        data.forEach(element=> delete element.text);
        data.forEach(element=> delete element.index);

        console.log(data);
        renderTable(data);
       
        button2.on("click", function() {

            // Select the input element and get the raw HTML node
                tbody.html("");
                // Initial filterdata
                var filterData=data;

                var datetimeInputValue = datetimeInput.property("value");
                var likeInputValue = likeInput.property("value");
                var quoteInputValue = quoteInput.property("value");
                var replyInputValue = replyInput.property("value");
                var retweetValue = retweetInput.property("value");
                var sentimentInputValue = sentimentInput.property("value");
                var textlengthInputValue = textlengthInput.property("value");


                if (datetimeInputValue != ""){
                    filterData=filterData.filter(function(element){return element.created_at.split('T')[0]===datetimeInputValue;}
                )}else{filterData=filterData;}

                //filter likes counts
                
                if (likeInputValue!= ""){
                    filterData=filterData.filter(function(element){return parseInt(element.like_count) === parseInt(likeInputValue) ;}
                )}else{filterData=filterData;}
                
                // filter quotecounts
                if (quoteInputValue!= ""){
                    filterData=filterData.filter(function(element){return parseInt(element.quote_count) === parseInt(quoteInputValue) ;}
                )}else{filterData=filterData;} 
                
                //filter reply count
                if (replyInputValue!= ""){
                    filterData=filterData.filter(function(element){return parseInt(element.reply_count) === parseInt(replyInputValue) ;}
                )}else{filterData=filterData;} 
                
                //retweet input
                if (retweetValue!= ""){
                    filterData=filterData.filter(function(element){return parseInt(element.retweet_count) === parseInt(retweetValue) ;}
                )}else{filterData=filterData;} 
                
                //sentiment input
                if (sentimentInputValue!= ""){
                    filterData=filterData.filter(function(element){return element.sentiment_Result === sentimentInputValue ;}
                )}else{filterData=filterData;} 

                //text length
                if (textlengthInputValue!= ""){
                    filterData=filterData.filter(function(element){return element.text_length === parseInt(textlengthInputValue) ;}
                )}else{filterData=filterData;} 


                renderTable(filterData);
            })   
})}

var button2 = d3.select("#filter-btn");
var tbody = d3.select("tbody");

// Render table function
function renderTable(d) {
    d.forEach( rows=> {
    var row = tbody.append("tr");
    Object.entries(rows).forEach(([key, value]) => {
      var cell = row.append("td");
      cell.text(value);
    });
  });
}

//Select the input element and get the raw HTML node
var datetimeInput = d3.select("#created_at");
var likeInput = d3.select("#like_count");
var quoteInput = d3.select("#quote_count");
var replyInput = d3.select("#reply_count");
var retweetInput = d3.select("#retweet_count");
var sentimentInput = d3.select("#sentiment_Result");
// var sentimentInput = d3.select("sentiment_Result_negative");
// var sentimentInput = d3.select("sentiment_Result_positive");
var textlengthInput = d3.select("#text_length");







// main function
var button = d3.selectAll(".dropdown-item");
button.on("click", function() {
    var stock = null;
    var stock = d3.event.target.id.toLowerCase();

    //display stock name
    d3.select("#dropdownMenu2").text(stock.toUpperCase())

    // datetimeInput.on("change"),function(event){}
    
    // tbody.html("");
    loadData(stock); // load json file

    
    
})