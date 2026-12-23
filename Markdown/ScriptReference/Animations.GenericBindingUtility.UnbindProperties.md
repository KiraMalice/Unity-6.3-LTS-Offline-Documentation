---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.UnbindProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.UnbindProperties.html"
source_sha256: b41c37a419fcc3bbc225c9de62797af97c6e12cf78df017bcdbd62ebdffc91f3
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).UnbindProperties

## Declaration

```csharp
public static void UnbindProperties(NativeArray<BoundProperty> boundProperties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundProperties | The list of [BoundProperty](Animations.BoundProperty.md) to unbind. |

### Description

Unbinds and frees all resources used by a list of [BoundProperty](Animations.BoundProperty.md).

Creating a BoundProperty that targets a serialized reference avoids garbage collection for its objects. If you forget to unbind and free the resources used by this BoundProperty, it may result in a memory leak.  
  
This method throws an ArgumentException if the boundProperties's NativeArray is not yet created.
