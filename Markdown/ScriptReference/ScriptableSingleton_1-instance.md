---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableSingleton_1-instance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableSingleton_1-instance.html"
source_sha256: 510ba225245e23bf7cc30a32e6a492944169940ac14f2b65ee2d29074f592043
---

# [ScriptableSingleton<T0>](ScriptableSingleton_1.md).instance

## Declaration

```csharp
public static T instance;
```

### Description

Gets the instance of the Singleton. Unity creates the Singleton instance when this property is accessed for the first time. If you use the [FilePathAttribute](FilePathAttribute.md), then Unity loads the data on the first access as well.
