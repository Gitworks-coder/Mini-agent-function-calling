from agent inport calculate_total_price
def test_calculate_total_price():
  #UnitTest validation: base 100 + 19.2% taxt must strictly equal 119.2
  assert calculate_total_price(100, o.192) == 119.2
  print("Unit test verificaion passed successfully")
if __name__ == "__main__":
  test_calculate_total_price()
