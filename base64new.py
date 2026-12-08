import base64
#so first we have to decode our message into bytes
secret="72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"
result1 =bytes.fromhex(secret)
print("the result is: ", result1)
Final_result = base64.b64encode(result1)
print("The encoding into base64 is: ", Final_result)