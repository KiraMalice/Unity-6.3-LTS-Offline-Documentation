---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.AsInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.AsInteger.html"
source_sha256: ef48e06065adab6c8a7a1eae9625572e74c3670535880bb49b7604910c164eb6
---

# [PlistElement](iOS.Xcode.PlistElement.md).AsInteger

## Declaration

```csharp
public int AsInteger();
```

### Returns

**int**
The value of the integer element.

### Description

Convenience function to convert to integer.

The method is equivalent to `((PlistElementInteger) el).value`. Throws exception if the element is not [PlistElementInteger](iOS.Xcode.PlistElementInteger.md).

```csharp
using System;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsIntegerExample
{
    [PostProcessBuild]
    public static void AsIntegerExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;
            
            // Retrieve the "UIDeviceFamily" entry and convert it to "int" using the helper AsInteger method
            int deviceFamily = rootDict["UIDeviceFamily"].AsInteger();
            
            // Check if both iPhones and iPads are supported 
            if (deviceFamily == 2)
            {
                // Do something
            }
            
            // If you make any changes, don't forget to save them to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
