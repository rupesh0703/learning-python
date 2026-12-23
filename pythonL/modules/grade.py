def cal_grade(marks):
    
   if marks<=0:
      return("No number less than or 0")
   elif marks>100:
         return("No more than 100")
   elif marks<=60:
      return("Fail")
   elif marks<=69:
         return("D")
   elif marks<=79:
         return("C")
   elif marks<=89:
         return("B")
   elif marks<=100:
         return("A")

         
    