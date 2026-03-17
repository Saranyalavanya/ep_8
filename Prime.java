import java.util.*;
class Prime{
public static void main(String args[]){
Scanner sc=new Scanner(System.in);
int n=sc.nextInt();
if(n==0||n==1){
return;
}
Boolean p=true;
for(int i=2;i<=n/2;i++)
{
if(n%i==0){
p= false;
break;
}
}
if(p){
System.out.println("Prime");
}
else{
System.out.println("Not a Prime");
}sc.close();
}
}