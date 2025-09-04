from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    # בכוונה יש כאן קוד שמחזיר שגיאה
    # כדי שתראה את NameError כמו בתמונה
    vpc_data = [{"VPC ID": vpc["VpcId"], "CIDR": vpc["CidrBlock"]} for vpc in vpcs["Vpcs"]]
    return {"data": vpc_data}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)