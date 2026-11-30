from flask import Flask,render_template,request
app=Flask(__name__)

def final_bill(func):
    def final(*args,**kwargs):
        data=func(*args,**kwargs)
        data["f_bill"]=data["t_u_c"]+data["tax_c"]
        return data
    return final

def tax_charges(func):
    def tax(*args,**kwargs):
        data=func(*args,**kwargs)
        data["tax_c"]=data["t_u_c"]*0.05
        return data
    return tax

def fixed_charges(func):
    def fixed(*args,**kwargs):
        data=func(*args,**kwargs)
        data["f_charges"]=100
        return data
    return fixed

def unit_charges(func):
    def unit(*args,**kwargs):
        data=func(*args,**kwargs)
        data["u_c1"]=0
        data["u_c2"]=0
        data["u_c3"]=0
        if data["unit_c"]<=100:
            data["u_c1"]=data["unit_c"]*2
        elif data["unit_c"]<=200:
            data["u_c1"]=100*2
            data["u_c2"]=(data["unit_c"]-100)*3
        else:
            data["u_c1"]=100*2
            data["u_c2"]=100*3
            data["u_c3"]=(data["unit_c"]-200)*5
        data["t_u_c"]=data["u_c1"]+data["u_c2"]+data["u_c3"]
        return data
    return unit
@final_bill
@tax_charges
@fixed_charges
@unit_charges       
def get_electricity_bill (c_id,c_name,unit_c):
    return{
        "c_id":c_id,
        "c_name":c_name,
        "unit_c":unit_c

    }

@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        c_id=request.form["c_id"]
        c_name=request.form["c_name"]
        unit_c=int(request.form["unit_c"])

        bill=get_electricity_bill(c_id,c_name,unit_c)
        return render_template("bill.html",bill=bill)
    return render_template("index.html")
if __name__=="__main__":
    app.run(debug=True)


