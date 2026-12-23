---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElementDict.CreateDict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElementDict.CreateDict.html"
source_sha256: c0ffbdb6e13cbb0b2c8b3d80aeb126568ad4a13ff98125ca63b4ec3d783f1b3a
---

# [PlistElementDict](iOS.Xcode.PlistElementDict.md).CreateDict

## Declaration

```csharp
public iOS.Xcode.PlistElementDict CreateDict(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the property. Use the official identifier (for example, `NSAppTransportSecurity`). |

### Returns

**PlistElementDict**
The new [PlistElementDict](iOS.Xcode.PlistElementDict.md) that this method creates.

### Description

Convenience method to set a property to a new dictionary element.

```csharp
using System;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistCreateDictExample
{
    [PostProcessBuild]
    public static void CreateDictExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;
            
            // Use CreateDict to create a new dictionary entry called "ExtraSettings" in the Info.plist file
            var dict = rootDict.CreateDict("ExtraSettings");
            
            // Use helper methods such as SetBoolean, SetString or SetDate to add new values to the dictionary
            dict.SetBoolean("AdminModeEnabled", true);
            dict.SetString("CustomPath", "/appname/Contents");
            dict.SetDate("AssetBuildDate", DateTime.Today);
            
            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
