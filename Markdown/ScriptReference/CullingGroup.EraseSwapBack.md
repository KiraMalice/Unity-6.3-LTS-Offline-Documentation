---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.EraseSwapBack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.EraseSwapBack.html"
source_sha256: 6f6b370068ad6534747b534fb8bc39affbaa65e9cadd51f08e1eca4730e3655f
---

# [CullingGroup](CullingGroup.md).EraseSwapBack

## Declaration

```csharp
public void EraseSwapBack(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the entry to erase. |

### Description

Erase a given bounding sphere by moving the final sphere on top of it.

This method also keeps the visibility information correctly synchronized, such that the correct onBecameVisible/onBecameInvisible callbacks will still be sent.

---

## Declaration

```csharp
public static void EraseSwapBack(int index,
T[] myArray,
ref int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the entry to erase. |
| myArray | An array of entries. |
| size | The number of entries in the array that are actually used. |

### Description

Erase a given entry in an arbitrary array by copying the final entry on top of it, then decrementing the number of entries used by one.

This method is designed to be used in conjunction with the other overload, for updating your own data arrays when an entry is deleted.
