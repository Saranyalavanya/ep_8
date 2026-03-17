import java.util.*;
class Solve{
public static void main(String args[]){
Scanner sc=new Scanner(System.in);
System.out.println("Enter a");
double a=sc.nextDouble();
System.out.println("Enter b");
double b=sc.nextDouble();
System.out.println("Enter Operations:+,-,*,%,/");
char c=sc.next().charAt(0);
double res;
switch(c){
case '+':
res=a+b;
System.out.println("Add"+res);
break;
case '-':
res=a-b;
System.out.println("Sub"+res);
case '*':
res=a*b;
System.out.println("Mul"+res);
case '/':
if(a!=0 && b!=0){
res=a/b;
System.out.println("Modulo"+res);
break;
}else{
System.out.println("Error");
break;
}
case '%':
if(a!=0 && b!=0){
res=a%b;
System.out.println("Div"+res);
break;
}else{
System.out.println("Error");
break;
}
default:
System.out.println("Error");
}
sc.close();
}
}