// Starting of Program
int buzzer = 13;


char val;

void setup() 
{  
pinMode(buzzer, OUTPUT);  

Serial.begin(9600);
}

void loop()
{
  while (Serial.available() > 0)
  {
  val = Serial.read();
  Serial.println(val);
  }

  if( val == 'F') // Buzzer On
    {
      digitalWrite(buzzer, HIGH); 
    }
 
  else if(val == 'S') //Buzzer Off
    {
    digitalWrite(buzzer, LOW);
    }
}
