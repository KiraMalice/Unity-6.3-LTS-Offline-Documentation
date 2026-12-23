---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-serializeInlineMappingsOnOneLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-serializeInlineMappingsOnOneLine.html"
source_sha256: 1936598cc6a2d041193f6911cb3f0578225c1376392c02d9b065ef768b1d7377
---

# [EditorSettings](EditorSettings.md).serializeInlineMappingsOnOneLine

## Declaration

```csharp
public static bool serializeInlineMappingsOnOneLine;
```

### Description

Forces Unity to write references and similar YAML structures on one line, which reduces version control noise.

When Unity reaches a line length of 80 characters it attempts to split the [YAML](../Manual/FormatDescription.md) data over multiple lines.
To avoid unwanted version control changes, this setting forces Unity to ignore the 80 character check.
Note: The Project Setting menu refers to this setting as \*\*Reduce version control noise\*\*.  
  
**Without setting**  
`m_MySerializedAssetReference: {fileID: 10304, guid: a2eb3ee376dd24a4f9221a30765d895b,`  
`type: 3}`  
  
**With setting**  
`m_MySerializedAssetReference: {fileID: 10304, guid: a2eb3ee376dd24a4f9221a30765d895b, type: 3}`
