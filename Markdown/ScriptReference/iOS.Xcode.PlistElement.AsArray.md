---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.AsArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.AsArray.html"
source_sha256: 62e8e9c06964567218c9a8ea0be11ed4cd45c153efa0b6c2e51a245ecaba419d
---

# [PlistElement](iOS.Xcode.PlistElement.md).AsArray

## Declaration

```csharp
public iOS.Xcode.PlistElementArray AsArray();
```

### Returns

**PlistElementArray**
The element as PlistElementArray.

### Description

Convenience function to convert to array element.

The method is equivalent to `(PlistElementArray) el`. Throws exception if the element is not [PlistElementArray](iOS.Xcode.PlistElementArray.md).

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsArrayExample
{
    [PostProcessBuild]
    public static void AsArrayExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Retrieve the supported orientations entry (which is called "UISupportedInterfaceOrientations" in the plist)
            var orientations = rootDict["UISupportedInterfaceOrientations"];

            // Use the AsArray helper method to convert the element to an array
            PlistElementArray orientationsArray = orientations.AsArray();
            
            // Add Portrait and PortraitUpsideDown as additional supported orientations
            orientationsArray.AddString("UIInterfaceOrientationPortrait");
            orientationsArray.AddString("UIInterfaceOrientationPortraitUpsideDown");

            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
