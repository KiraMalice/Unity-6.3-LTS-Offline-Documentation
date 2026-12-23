---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.html"
source_sha256: ccc6210c4dd68bb23e2907f08ef6ebcf3bffd53a674ad2ecdf4f2781cafd0b5f
---

# PlistElement

class in
UnityEditor.iOS.Xcode

## Declaration

```csharp

```

### Description

Represents a plist element.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class PlistElementAsArrayExample
{
    [PostProcessBuild]
    public static void AsArrayExample(BuildTarget buildTarget, string pathToBuiltProject)
    {
        if (buildTarget == BuildTarget.iOS) 
        {
            // Read the contents of the Info.plist file that was generated during the build
            string plistPath = pathToBuiltProject + "/Info.plist";
            PlistDocument plist = new PlistDocument();
            plist.ReadFromFile(plistPath);
       
            // Get root plist element
            PlistElementDict rootDict = plist.root;

            // Retrieve the supported orientations entry (which is called "UISupportedInterfaceOrientations" in the plist)
            var orientations = rootDict["UISupportedInterfaceOrientations"];

            // Use the AsArray helper method to convert the element to an array
            PlistElementArray orientationsArray = orientations.AsArray();
            
            // Add Portrait and PortraitUpsideDown as additional supported orientations
            orientationsArray.AddString("UIInterfaceOrientationPortrait");
            orientationsArray.AddString("UIInterfaceOrientationPortraitUpsideDown");

            // Write the changes to the Info.plist file
            plist.WriteToFile(plistPath);
        }
    }
}
```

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
