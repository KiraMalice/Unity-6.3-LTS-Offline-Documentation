---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.GetPathsToOSFonts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.GetPathsToOSFonts.html"
source_sha256: ff817d442bbe44cb9d6b129cbdcd946ccd175ca1129d861900d242d1efb4e9ae
---

# [Font](Font.md).GetPathsToOSFonts

## Declaration

```csharp
public static string[] GetPathsToOSFonts();
```

### Returns

**string[]**
An array of the file paths of all fonts installed on the machine.

### Description

Gets the file paths of the fonts that are installed on the operating system.

This function lets you get the file paths and names of all the fonts installed on the machine. You can use these paths in conjunction with the [Font](Font.Font.md)-ctor constructor to create new Font objects.
