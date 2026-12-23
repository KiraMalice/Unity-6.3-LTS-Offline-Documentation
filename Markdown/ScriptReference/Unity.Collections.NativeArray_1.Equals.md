---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.Equals.html"
source_sha256: 750a72a27d2750c5209fd282399ed93ab53e50871f7a85259ae4bb1916b135f1
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).Equals

## Declaration

```csharp
public bool Equals(NativeArray<T> other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The NativeArray to compare against. |

### Returns

**bool**
True if the two NativeArray instances are the same, false otherwise.

### Description

Compares two [NativeArray<T0>](Unity.Collections.NativeArray_1.md) instances.

Two [NativeArray<T0>](Unity.Collections.NativeArray_1.md) instances are considered the same if they point to the same underlying memory buffer, and
have the same length.

---

## Declaration

```csharp
public bool Equals(object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to compare against. |

### Returns

**bool**
True if the NativeArray and the object are the same, false otherwise.

### Description

Compares a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) instance and an object.

A NativeArray and an object are considered the same if they point to the same underlying memory buffer, and have the same length.
