---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElementDict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElementDict.html"
source_sha256: c175512662eb854350779442d02386c9c398d331c965d3de9dcc1ad6ae4cda77
---

# PlistElementDict

class in
UnityEditor.iOS.Xcode

/

Inherits from:[iOS.Xcode.PlistElement](iOS.Xcode.PlistElement.md)

## Declaration

```csharp

```

### Description

Represents a dictionary element in plist document.

```csharp
using System;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistDocumentExample
{
    [PostProcessBuild]
    public static void PlistDocumentAPIExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
    
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Use helper methods such as SetBoolean, SetInteger or SetDate to modify or create new Info.plist entries
            // If a specified key doesn't already exist in the Info.plist, a new entry will be created
            rootDict.SetBoolean("ExampleBoolean", true);
            rootDict.SetInteger("ExampleInteger", 10);
            rootDict.SetDate("ExampleDate", DateTime.Today);

            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [this[string]](iOS.Xcode.PlistElementDict.Index_operator.md) | Convenience method to access the stored values. |
| [values](iOS.Xcode.PlistElementDict-values.md) | The values stored in the dictionary element. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PlistElementDict](iOS.Xcode.PlistElementDict-ctor.md) | Creates new dictionary element. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateArray](iOS.Xcode.PlistElementDict.CreateArray.md) | Convenience method to set a property to a new array element. |
| [CreateDict](iOS.Xcode.PlistElementDict.CreateDict.md) | Convenience method to set a property to a new dictionary element. |
| [SetBoolean](iOS.Xcode.PlistElementDict.SetBoolean.md) | Convenience method to set a boolean property. |
| [SetDate](iOS.Xcode.PlistElementDict.SetDate.md) | Convenience method to set a date property. |
| [SetInteger](iOS.Xcode.PlistElementDict.SetInteger.md) | Convenience method to set an integer property. |
| [SetReal](iOS.Xcode.PlistElementDict.SetReal.md) | Convenience method to set an real property. |
| [SetString](iOS.Xcode.PlistElementDict.SetString.md) | Convenience method to set a string property. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [this[string]](iOS.Xcode.PlistElement.Index_operator.md) | Convenience method to access properties of a dictionary element. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsArray](iOS.Xcode.PlistElement.AsArray.md) | Convenience function to convert to array element. |
| [AsBoolean](iOS.Xcode.PlistElement.AsBoolean.md) | Convenience function to convert to bool. |
| [AsDate](iOS.Xcode.PlistElement.AsDate.md) | Convenience function to convert to date. |
| [AsDict](iOS.Xcode.PlistElement.AsDict.md) | Convenience function to convert to dictionary element. |
| [AsInteger](iOS.Xcode.PlistElement.AsInteger.md) | Convenience function to convert to integer. |
| [AsReal](iOS.Xcode.PlistElement.AsReal.md) | Convenience function to convert to float. |
| [AsString](iOS.Xcode.PlistElement.AsString.md) | Convenience function to convert to string. |
