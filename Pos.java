import java.util.*;
class Pos{
public static void main(String args[]){
Scanner sc=new Scanner(System.in);
int a=sc.nextInt();
if(a>0 && a!=0){
System.out.println("Pos");
}else if(a<0){
System.out.println("Neg");
}
else{
System.out.println("Zero");
}
sc.close();
}
}