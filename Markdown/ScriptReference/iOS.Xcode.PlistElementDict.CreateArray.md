---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElementDict.CreateArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElementDict.CreateArray.html"
source_sha256: d22576a25a9005c22a83ee47fd7f7c9bdfe9580946e561fca3b27fe919640065
---

# [PlistElementDict](iOS.Xcode.PlistElementDict.md).CreateArray

## Declaration

```csharp
public iOS.Xcode.PlistElementArray CreateArray(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the property. Use the official identifier (for example, `UISupportedExternalAccessoryProtocols`). |

### Returns

**PlistElementArray**
The new [PlistElementArray](iOS.Xcode.PlistElementArray.md) that this method creates.

### Description

Convenience method to set a property to a new array element.

If the key already exists, this method overwrites the existing value with a new empty array. Use this method to initialize configuration arrays in `Info.plist`, such as supported interface orientations, background modes, or URL scheme lists, before you add values using the returned array element.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistCreateArrayExample
{
    [PostProcessBuild]
    public static void CreateArrayExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Use CreateArray to create a new array entry called "AdditionalInfo" in the Info.plist file
            rootDict.CreateArray("AdditionalInfo");
            
            // Get the reference to the newly created "AdditionalInfo" array
            var array = rootDict["AdditionalInfo"].AsArray();
            
            // Use helper methods such as AddString, AddInteger or AddBoolean to add new values to the array
            array.AddString("PluginInfo");
            array.AddString("Disabled");
            array.AddInteger(75);
            array.AddBoolean(false);
            
            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```
