---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElementDict.SetReal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElementDict.SetReal.html"
source_sha256: d754cbad9f6be041750a240caee52f8cba4470b3bdd5c8f49015973a7f9ed174
---

# [PlistElementDict](iOS.Xcode.PlistElementDict.md).SetReal

## Declaration

```csharp
public void SetReal(string key,
float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the property. |
| val | The value of the property. |

### Description

Convenience method to set an real property.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistSetRealExample
{
    [PostProcessBuild]
    public static void SetRealExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;
            
            // Use SetReal to modify an existing Float number entry in the Info.plist or create a new entry if the specified key doesn't exist 
            // The example below will create a new Float entry called "ExampleFloat" with "5.5" as the value
            rootDict.SetReal("FloatKey", 5.5f);
            
            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
