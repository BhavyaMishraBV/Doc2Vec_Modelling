package honors_360;
import java.io.*;
import java.util.Scanner;

public class Honors_360 
{
    
    public static void main(String[] args) throws Exception
    {
        if (args.length > 0)
        {
            Concepts.dataDir = args[0];
        }
        Scanner input=new Scanner(System.in);
        System.out.print("Enter the ID you want to search for:: ");
        String id=input.next(); 
        Concepts sample=new Concepts(id);
        boolean a=findInActive(id);
        if (!a)
        {
            System.exit(0);
        }
        System.out.print("The term associated with it is:: ");
        sample.findDescription(id,true);
        System.out.println();
        sample.findParent();
        System.out.println();
        sample.findChild();
        System.out.println();
        sample.findRelationships();
    }
    public static boolean findInActive(String id)throws Exception
    {
        File Concept = new File(Concepts.dataDir, "Concept.txt");
        BufferedReader C= new BufferedReader(new FileReader(Concept));
        String s;
        int a=0;
        while((s=C.readLine())!=null)
        {
            String[] temp = s.split("\t");
            
            if (temp[0].equals(id))
            {
                a++;
                if(temp[2].equals("0"))
                {
                    System.out.println("the concept is inactive currently");
                    return(false);
                    
                }
                
            }            
        }
        if(a==0)
        {
                System.out.println("The concept id doesn't match any in the database");
                return (false);
        }
        return (true);
    }
    
     
    
    
}    

