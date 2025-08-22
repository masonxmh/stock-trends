console.log("js imported");

d3.json("/appl").then(function(test){

    var tbody = d3.select(".results");
    function renderTable(data) {
        data.forEach(element =>{
            var row = tbody.append("tr");
            Object.entries(element).forEach(([key, value]) => {
                // console.log(value)
                var cell = row.append("td");
                cell.text(value);
            })
        })
    }
    renderTable(test);

});
