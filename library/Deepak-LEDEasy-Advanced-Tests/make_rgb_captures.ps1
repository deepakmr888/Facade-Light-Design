Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition @'
using System;using System.Drawing;using System.Drawing.Imaging;using System.Runtime.InteropServices;
public class OpaqueScreenCopy {
 public static long Convert(string src,string dest){
  using(Bitmap b=new Bitmap(src))using(Bitmap o=new Bitmap(b.Width,b.Height,PixelFormat.Format24bppRgb)){
   Rectangle r=new Rectangle(0,0,b.Width,b.Height);BitmapData s=b.LockBits(r,ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);BitmapData d=o.LockBits(r,ImageLockMode.WriteOnly,PixelFormat.Format24bppRgb);
   if(s.Stride<=0||d.Stride<=0)throw new Exception("Unexpected bitmap stride");
   byte[] input=new byte[s.Stride*b.Height],output=new byte[d.Stride*b.Height];Marshal.Copy(s.Scan0,input,0,input.Length);long alpha=0;
   for(int y=0;y<b.Height;y++)for(int x=0;x<b.Width;x++){int i=y*s.Stride+x*4,j=y*d.Stride+x*3;output[j]=input[i];output[j+1]=input[i+1];output[j+2]=input[i+2];if(input[i+3]!=255)alpha++;}
   Marshal.Copy(output,0,d.Scan0,output.Length);b.UnlockBits(s);o.UnlockBits(d);o.Save(dest,ImageFormat.Png);
   using(Bitmap v=new Bitmap(dest)){
    BitmapData q=v.LockBits(r,ImageLockMode.ReadOnly,PixelFormat.Format24bppRgb);byte[] actual=new byte[q.Stride*v.Height];Marshal.Copy(q.Scan0,actual,0,actual.Length);v.UnlockBits(q);
    for(int y=0;y<v.Height;y++)for(int x=0;x<v.Width*3;x++)if(actual[y*q.Stride+x]!=output[y*d.Stride+x])throw new Exception("RGB changed during PNG encoding");
   }
   return alpha;
  }
 }
}
'@ -ReferencedAssemblies System.Drawing
$source=Join-Path $PSScriptRoot 'evidence';$target=Join-Path $PSScriptRoot 'evidence-rgb';New-Item -ItemType Directory -Force $target|Out-Null;$manifest=@();$i=0
foreach($f in Get-ChildItem -LiteralPath $source -Recurse -Filter '*.png'){
 $rel=$f.FullName.Substring($source.Length+1);$out=Join-Path $target $rel;New-Item -ItemType Directory -Force (Split-Path $out)|Out-Null
 $alpha=[OpaqueScreenCopy]::Convert($f.FullName,$out);$manifest+=@{file=$rel;sourceNonOpaquePixels=$alpha;RGBPreservedExactly=$true};$i++;if($i%100 -eq 0){Write-Output ('Verified RGB copies: '+$i)}
}
$manifest|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'Screenshot-Encoding-Verification.json');Write-Output ('Finished '+$i+' lossless RGB screenshot copies; raw captures preserved')
