---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableSingleton_1.Save.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableSingleton_1.Save.html"
source_sha256: 35044a1354ed21ab619834c2583962057717145565e1816de47d5f7d0a1b3696
---

# [ScriptableSingleton<T0>](ScriptableSingleton_1.md).Save

## Declaration

```csharp
protected void Save(bool saveAsText);
```

### Parameters

| Parameter | Description |
| --- | --- |
| saveAsText | If true then the file is saved as text, if false it is saved as binary. |

### Description

Saves the current state of the ScriptableSingleton.

Call `Save` to save the current state of the ScriptableSingleton to disk for persistence. If you call this function and your class has no [FilePathAttribute](FilePathAttribute.md), then saving has no effect.  
  
**Note**: Don't call this method from [ScriptableObject.OnValidate](ScriptableObject.OnValidate.md) because the singleton can be in the process of reading its data from a file, which causes an error.  
  
Additional resources: [GetFilePath](ScriptableSingleton_1.GetFilePath.md).
