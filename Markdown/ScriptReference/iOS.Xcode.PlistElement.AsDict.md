---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.AsDict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.AsDict.html"
source_sha256: c45aa72a79abcd9cba583d765ae5ce5934fc334e2d75d324b69ef3544b352745
---

# [PlistElement](iOS.Xcode.PlistElement.md).AsDict

## Declaration

```csharp
public iOS.Xcode.PlistElementDict AsDict();
```

### Returns

**PlistElementDict**
The element as PlistElementDict.

### Description

Convenience function to convert to dictionary element.

The method is equivalent to `(PlistElementDict) el`. Throws exception if the element is not [PlistElementDict](iOS.Xcode.PlistElementDict.md).

```csharp
using System;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsDictExample
{
    [PostProcessBuild]
    public static void AsDictExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Retrieve an Info.plist element and convert it to "PlistElementDict" using the helper AsDict method
            // If the provided element doesn't exist, an exception will be thrown
            PlistElementDict exampleDict = rootDict["ExampleDict"].AsDict();
            
            // If you make any changes, don't forget to save them to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
