---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistDocument.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistDocument.html"
source_sha256: 5dbdfdfa1ac794ea8d097c384590eff65b912a489bad56fcf2a6943878b25c47
---

# PlistDocument

class in
UnityEditor.iOS.Xcode

## Declaration

```csharp

```

### Description

Represents an Apple property list document. For more information on property lists, refer to [Apple's documentation](https://developer.apple.com/library/archive/documentation/General/Conceptual/DevPedia-CocoaCore/PropertyList.html#//apple_ref/doc/uid/TP40008195-CH44).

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
| [root](iOS.Xcode.PlistDocument-root.md) | The root element of the property list document. |
| [version](iOS.Xcode.PlistDocument-version.md) | The version of the property list document. At the moment Apple uses '1.0' for all property list files. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PlistDocument](iOS.Xcode.PlistDocument-ctor.md) | Creates a new property list document instance. |

### Public Methods

| Method | Description |
| --- | --- |
| [Create](iOS.Xcode.PlistDocument.Create.md) | Create a new property list Document. |
| [ReadFromFile](iOS.Xcode.PlistDocument.ReadFromFile.md) | Reads the document from a file identified by the given path. |
| [ReadFromStream](iOS.Xcode.PlistDocument.ReadFromStream.md) | Reads the project from the given text reader. |
| [ReadFromString](iOS.Xcode.PlistDocument.ReadFromString.md) | Reads the document from the given string. |
| [WriteToFile](iOS.Xcode.PlistDocument.WriteToFile.md) | Writes the project contents to the specified file. |
| [WriteToStream](iOS.Xcode.PlistDocument.WriteToStream.md) | Writes the document contents to the specified text writer. |
| [WriteToString](iOS.Xcode.PlistDocument.WriteToString.md) | Writes the document contents to a string. |
