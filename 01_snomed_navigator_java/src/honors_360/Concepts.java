package honors_360;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.HashSet;
  

public class Concepts 
{
    // Folder that holds Concept.txt, Description.txt and Relationship.txt
    // (SNOMED CT RF2 Snapshot files). Pass a different folder as the first
    // command-line argument; defaults to a "data" folder next to where you run it.
    static String dataDir = "data";

    private String id;
    
    Concepts(){};
    Concepts(String a)
    {
        this.id=a;
    }
    
    public void findDescription(String id, boolean fullDescription)throws Exception
    {
        File Description = new File(dataDir, "Description.txt");
        BufferedReader dscHandler= new BufferedReader(new FileReader(Description));
        String newLine;
        int count=0;
        while((newLine=dscHandler.readLine())!=null)
        {
            if (fullDescription)
            {                
                String[] temp = newLine.split("\t");            
                if (temp[4].equals(id)&&!temp[2].equals("0")&&temp[6].equals("900000000000003001"))
                {
                    count++;
                    System.out.print(temp[7]);
                    break;
                }
            }
            else{
                
                String[] temp = newLine.split("\t");            
                if (temp[4].equals(id)&&!temp[2].equals("0"))
                {
                    count++;
                    System.out.print(temp[7]);
                    break;
                }
            }
                
            
        }
        if(count==0)
        {
                System.out.println("The concept's description isnt found");
        }
    }    
    public void findChild()throws Exception
    {
        File Relation = new File(dataDir, "Relationship.txt");
        BufferedReader R= new BufferedReader(new FileReader(Relation));
        String r;
        int a=0;
        while((r=R.readLine())!=null)
        {
            String[] temp = r.split("\t");            
            if (temp[5].equals(id)&&!temp[2].equals("0"))
            {
                if(temp[7].equals("116680003"))
                {
                    a++;
                    if (a==1)
                    {
                        System.out.println("The Children/child are/is:-");
                    }
                    System.out.print(a+"::");
                    findDescription(temp[4],true);
                    System.out.println();
                }
            }
        } 
        if (a==0)
        {
            System.out.println("The concept does not have a child");
        }
    }            
    public void findParent()throws Exception
    {
        File Relation = new File(dataDir, "Relationship.txt");
        BufferedReader relationHandler= new BufferedReader(new FileReader(Relation));
        String line;
        int count=0;
        while((line=relationHandler.readLine())!=null)
        {
            String[] temp = line.split("\t");            
            if (temp[4].equals(id)&&!temp[2].equals("0"))
            {
                if(temp[7].equals("116680003"))
                {
                    count++;
                    if (count==1)
                    {
                        System.out.println("The parents are:-");
                    }
                    System.out.print(count+"::");
                    findDescription(temp[5],true);
                    System.out.println();
                }
            }
        } 
        if (count==0)
        {
            System.out.println("The concept is a root concept and thus does not have parent");
        }
    }    
    public void findRelationships()throws Exception
    {
        ArrayList<String> listTemp=new ArrayList<>();
        ArrayList<String> Groups=new ArrayList<>();
        
        File Relation = new File(dataDir, "Relationship.txt");
        BufferedReader relationHandler= new BufferedReader(new FileReader(Relation));
        
        String line;
        while((line=relationHandler.readLine())!=null)
        {
            String[] temp = line.split("\t");            
            if (temp[4].equals(id)&&!temp[2].equals("0")&&!temp[7].equals("116680003"))
            {
                listTemp.add(temp[5]); //adding is a relationship details
                listTemp.add(temp[7]);
                listTemp.add(temp[6]);//adding group number
                Groups.add(temp[6]);
            }
        }
        
        HashSet<String> hset = new HashSet<String>(Groups);
        
        if(!listTemp.isEmpty())
        {
            System.out.println("The Lateral relationships are::");
        }
        
        if(listTemp.isEmpty())
        {
            System.out.println("NO ATTRIBUTES");
        }
        String[] GrSet = hset.toArray(new String[hset.size()]);
        
        int gC=0;
        for (int group=0;group<hset.size();group++)
        {
           
            for(int i=0;i<listTemp.size()-2;i=i+3)
             {
                
                String check=GrSet[group];
               
                if(listTemp.get(i+2).equals(check))
                {
                    if(gC==0)
                    {
                        System.out.println("group "+(group+1) +"::");
                        gC++;
                    }
                    findDescription(listTemp.get(i+1),true);
                    System.out.print("->");
                    findDescription(listTemp.get(i),true);
                    System.out.println();
                }
            }
            gC=0;
        }
        
        
    }
    
}

