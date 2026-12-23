---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Property_1.Set.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Property_1.Set.html"
source_sha256: 709b756587d1eabcd0eb394a52be607bcf1788d2b47ed87f7ea09645fb92988c
---

# [Property<T0>](Unity.Android.Gradle.Property_1.md).Set

## Declaration

```csharp
public void Set(T value,
Unity.Android.Gradle.AssignType assignType);
```

## Declaration

```csharp
public void Set(T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Property value. |
| assignType | Property assign type. |

### Description

Sets the property value.

Unity throws an exception if one of the parent elements was removed from the file or has a raw value set.
