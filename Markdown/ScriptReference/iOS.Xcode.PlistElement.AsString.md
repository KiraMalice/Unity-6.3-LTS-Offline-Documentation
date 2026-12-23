---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.AsString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.AsString.html"
source_sha256: 1e642c16dbe9b158da08e2a31d092c2657a3a86c6c999d883c6093f245098fa6
---

# [PlistElement](iOS.Xcode.PlistElement.md).AsString

## Declaration

```csharp
public string AsString();
```

### Returns

**string**
The value of the string element.

### Description

Convenience function to convert to string.

The method is equivalent to `((PlistElementString) el).value`. Throws exception if the element is not [PlistElementString](iOS.Xcode.PlistElementString.md).

```csharp
using System;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsStringExample
{
    [PostProcessBuild]
    public static void AsStringExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Retrieve the "CFBundleVersion" entry and convert it to "string" using the helper AsString method
            string buildVersion = rootDict["CFBundleVersion"].AsString();
            
            // If you make any changes, don't forget to save them to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
