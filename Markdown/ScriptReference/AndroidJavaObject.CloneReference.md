---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.CloneReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.CloneReference.html"
source_sha256: e8b784a01afbdb9d0aa18d0e4a4bf11608ff2621b14c3d0b84d19b1cb6cdb705
---

# [AndroidJavaObject](AndroidJavaObject.md).CloneReference

## Declaration

```csharp
public AndroidJavaObject CloneReference();
```

### Returns

**AndroidJavaObject**
A new C# object which references the same Java object as the original instance.

### Description

Creates a clone of the C# object that references the same Java object.

Allows you to create multiple C# instances referencing the same Java object. The Java object will be excluded from garbage collection until all the C# references to it are disposed or garbage collected.
If you call this method on an [AndroidJavaClass](AndroidJavaClass.md) instance, the returned clone's type will also be AndroidJavaClass.
