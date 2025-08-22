// function load json
function loadData(stock,start,end) {
    
        
    d3.json(`/api/${stock}`, function(data){
        
        console.log(data);
        // data.forEach(element=>console.log(element.created_at));
        // data.forEach(element=>console.log(element.created_at));


        // convert data time string to date time
        console.log(start);
        console.log(end);
        // add new key value pair to each dict
        data.forEach(element=>element['dtdate'] = Date.parse(element.created_at));
        console.log(data);
        // filter date
        var filteredData = data.filter(function (d) {
            return d.dtdate >=start && d.dtdate <= end;
        })
        // sort the data by time
        var displayData = filteredData.reverse();
        console.log(displayData);
        
        // retrieve display data
        var index = 0;
        // sample at the beginning
        renderDisplay(displayData[index])
        var sbutton =  d3.select("#sample-btn");
        sbutton.on("click", function() {
            // reset display board
            demo.html("");
            index = index+1;
            renderDisplay(displayData[index])
        })
       
        //plotly
        //bar plot
        barPlot(displayData);
        //scatter plot
        scatterPlot(displayData);
        //Time Series
        d3.csv("../static/data/stock_price.csv", function(data_csv){
            timeSeriesPlot(data_csv,stock);
            
            
        })
    }
)}
//sample data card function
var demo=d3.select("#sample-data");
function renderDisplay(sdata){
    // console.log(sdata);
    Object.entries(sdata).forEach(([key,value]) =>{
    var row = demo.append("tr");
    row.append("td").text(`${key}`+':\u00A0\u00A0\u00A0\u00A0'+`${value}`);
    })
}


//bar plot function
function barPlot(sample){
    var num_positive = sample.filter(function(d){
        return d.sentiment_Result === "positive";
    })
    // console.log(num_positive);
    var num_negtive = sample.filter(function(d){
        return d.sentiment_Result === "negative";
    })
    


    //Create the Trace
    var trace2= {
        y: ['postive'],
        x: [num_positive.length],
        hovertext: 'Positive',
        hoverinfo: "hovertext",
        type: "bar",
        orientation: "h"
    };
    var trace1 = {
        y:['negtive'],
        x:[num_negtive.length],
        hovertext: 'Negtive',
        hoverinfo: "hovertext",
        type: "bar",
        orientation: "h"
    }
            
    //Create the data array for the plot
    var data = [trace1,trace2];
    //Create layout
    var layout = {
        margin: {
            l: 100,
            r: 20,
            t: 30,
            b: 20
        },
        width:600,
        height:200,
        title: 'Number of Sentiment Bar Plot',
    };
    //console.log(data);
    return Plotly.newPlot("bar", data, layout);
}
//unpack function
function unpack(rows, key) {
    return rows.map(function(row) { return row[key]; })
  };

// Scatter Plot
function scatterPlot(sample){

    
    var trace1 = {
        type: "scatter",
        mode: "markers",
        name: 'text length',
        x: Array.from({length: sample.length}, (_, i) => i + 1),
        y: unpack(sample,'text_length'),
        marker: { size: 8 }
    }
  
    var data = [trace1];

    var layout = {
    title: {text:'Text Length'},
    xaxis: {title:{text:'Tweets'}},
    yaxis: {title:{text:'Text Length'}}
    };

    Plotly.newPlot('scatter', data, layout);
}

// Time Series Plot
function timeSeriesPlot(s_data,n){
var trace1 = {
    type: "scatter",
    mode: "lines",
    name: n.toUpperCase(),
    x: unpack(s_data, 'Date'),
    y: unpack(s_data,n.toUpperCase()).map(parseFloat),
    line: {color: '#17BECF'}
  }
  
//   var trace2 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'AMD',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'AMD').map(parseFloat),
//     line: {color: '#7F7F7F'}
//   }
//   var trace3 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'AMZN',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'AMZN').map(parseFloat),
//     line: {color: '#1f77b4'}
//   }
//   var trace4 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'BABA',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'BABA').map(parseFloat),
//     line: {color: '#ff7f0e'}
//   }
//   var trace5 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'FB',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'FB').map(parseFloat),
//     line: {color: '#2ca02c'}
//   }
//   var trace6 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'MSFT',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'MSFT').map(parseFloat),
//     line: {color: '#d62728'}
//   }
//   var trace7 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'NFLX',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'NFLX').map(parseFloat),
//     line: {color: '#9467bd'}
//   }
//   var trace8 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'NVDA',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'NVDA').map(parseFloat),
//     line: {color: '#8c564b'}
//   }
//   var trace9 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'TSLA',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'TSLA').map(parseFloat),
//     line: {color: '#e377c2'}
//   }
//   var trace10 = {
//     type: "scatter",
//     mode: "lines",
//     name: 'TWTR',
//     x: unpack(s_data, 'Date'),
//     y: unpack(s_data, 'TWTR').map(parseFloat),
//     line: {color:  '#bcbd22'}
//   }


  var data = [trace1];
  
  var layout = {
    title: `${n.toUpperCase()} Closing Price`,
  };
  
  Plotly.newPlot('timeSeries', data, layout);
  }



//========================================================



// main function
var button = d3.selectAll(".dropdown-item");
button.on("click", function() {
    var stock = null;
    var stock = d3.event.target.id.toLowerCase();

    //display stock name
    d3.select("#dropdownMenu2").text(stock.toUpperCase())

    //take start time value
    // grab references to the input element and the output div
    d3.select("#startTimeInput").on("change", function(event){
        var inputStartTime = []; 
        var inputStartTime  = d3.event.target.value;
        d3.select("#endTimeInput").on("change", function(event){
        var inputEndTime = []; 
        inputEndTime  = d3.event.target.value;
        var inSTime =  Date.parse(inputStartTime);
        var inETime =  Date.parse(inputEndTime);
        console.log(inSTime);
        console.log(inETime);
        demo.html("");

        loadData(stock, inSTime, inETime); // load json file

        })
    })
})










