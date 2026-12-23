---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.IMultipartFormSection-fileName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.IMultipartFormSection-fileName.html"
source_sha256: 6bd995885f6b4077d4ad12f0f49c860a10bb251d99251fbddfffb438e60e9a3c
---

# [IMultipartFormSection](Networking.IMultipartFormSection.md).fileName

## Declaration

```csharp
public string fileName;
```

### Returns

**string**
The desired file name of this section, or `null` if this is not a file section.

### Description

Returns a string denoting the desired filename of this section on the destination server.

If this property returns a non-null string, then this is assumed to be a file section, and the file's name will be defined by the returned string.  
  
If you do not wish your section to be a file section, simply return `null` from this property.
