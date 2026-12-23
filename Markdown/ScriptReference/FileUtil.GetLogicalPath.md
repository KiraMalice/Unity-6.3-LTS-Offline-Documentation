---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.GetLogicalPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.GetLogicalPath.html"
source_sha256: a7f0f4b847e7dfbc4b59f8be1a0e6dcfc367c2c288dbc88ab5573c63ec713ca7
---

# [FileUtil](FileUtil.md).GetLogicalPath

## Declaration

```csharp
public static string GetLogicalPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Physical path. |

### Returns

**string**
Logical path.

### Description

Converts a physical path to a logical path.

Logical paths in Unity are virtual paths which point to real (or "physical") file and directory paths on disk. They're designed to be shorter and simpler, making them easier to work with than the real file paths. For example in Unity you might see a logical path such as:  
  
**Packages/MyPackage/MyFile.txt**  
  
Which points to a physical file at:  
  
**C:/Users/SomeUser/MyProject/Library/PackageCache/MyPackage@fingerprint/MyFile.txt**  
  
When working inside Unity, these mappings occur automatically, so in most situations you do not need to call these methods to convert from logical to physical paths. However in certain situations if you are working with external tools that are unaware of Unity's logical paths, you may need to use these methods to provide the mapping between logical and physical paths.  
  
Additional resources: [FileUtil.GetPhysicalPath]
