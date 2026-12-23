---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.AsDate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.AsDate.html"
source_sha256: 5de1bc8bc6388afc0740d3645439f151c48a279e8dcd477e951770fbd45baba8
---

# [PlistElement](iOS.Xcode.PlistElement.md).AsDate

## Declaration

```csharp
public DateTime AsDate();
```

### Returns

**DateTime**
The value of the date element.

### Description

Convenience function to convert to date.

The method is equivalent to `((PlistElementDate) el).value`. Throws exception if the element is not [PlistElementDate](iOS.Xcode.PlistElementDate.md).

```csharp
using System;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsDateExample
{
    [PostProcessBuild]
    public static void AsDateExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Retrieve an Info.plist element and convert it to "DateTime" using the helper AsDate method
            // If the provided element doesn't exist, an exception will be thrown
            DateTime exampleDate = rootDict["ExampleData"].AsDate();
            
            // If you make any changes, don't forget to save them to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
