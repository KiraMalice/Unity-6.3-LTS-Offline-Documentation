---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElementDict.SetDate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElementDict.SetDate.html"
source_sha256: 07bb8921d5a52f66f7055f276307a71f4af4ff516d2aedaf074a87ab2dbecd07
---

# [PlistElementDict](iOS.Xcode.PlistElementDict.md).SetDate

## Declaration

```csharp
public void SetDate(string key,
DateTime val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the property. |
| val | The value of the property. |

### Description

Convenience method to set a date property.

```csharp
using System;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistSetDateExample
{
    [PostProcessBuild]
    public static void SetDateExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Use SetDate to modify an existing Date entry in the Info.plist or create a new entry if the specified key doesn't exist 
            // The example below will create a new entry called "ExampleDate" with today's date as value
            rootDict.SetDate("ExampleDate", DateTime.Today);
            
            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
