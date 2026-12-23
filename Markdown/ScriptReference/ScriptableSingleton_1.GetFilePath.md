---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableSingleton_1.GetFilePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableSingleton_1.GetFilePath.html"
source_sha256: 924947dcd8fd1c939d4b16ebfa837cd84400237187112eb928c854a173f50732
---

# [ScriptableSingleton<T0>](ScriptableSingleton_1.md).GetFilePath

## Declaration

```csharp
protected static string GetFilePath();
```

### Returns

**string**
The file path where this ScriptableSingleton is saved to.

### Description

Get the file path where this ScriptableSingleton is saved to.

If you call this function and your class has no [FilePathAttribute](FilePathAttribute.md), then an empty string is returned.
