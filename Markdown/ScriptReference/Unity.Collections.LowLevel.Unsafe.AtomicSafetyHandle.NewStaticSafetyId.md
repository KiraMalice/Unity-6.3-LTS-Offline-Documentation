---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.html"
source_sha256: 926f7b07539f1df8271c0d01e17affd083dd7198b1bbfff6f17ecd7b2a046153
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).NewStaticSafetyId

## Declaration

```csharp
public static int NewStaticSafetyId(byte* ownerTypeNameBytes,
int byteCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ownerTypeNameBytes | The name of the scripting type that owns the [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md), to be embedded in error messages involving the handle. This must be a UTF8-encoded byte array, and doesn't have to be null-terminated. |
| byteCount | The number of bytes in the `ownerTypeNameBytes` array, excluding the optional null terminator. |

### Returns

**int**
The newly allocated safety ID.

### Description

Allocates a new static safety ID to store information for the provided type.

After creating a new static safety ID, use [SetStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetStaticSafetyId.md) to assign it to the applicable [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) instances.  
  
The job debugger uses this static safety ID to look up the provided type's name, and any custom error messages created with [SetCustomErrorMessage](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.md). Without
this information, the job debugger can only give general error messages that might not clearly identify the source of the error.

---

## Declaration

```csharp
public static int NewStaticSafetyId();
```

### Returns

**int**
The newly allocated safety ID.

### Description

Allocates a new static safety ID, to store information for the provided type T.

After creating a new static safety ID, use [SetStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetStaticSafetyId.md) to assign it to the applicable [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) instances.  
  
The job debugger uses this static safety ID to look up the provided type's name, and any custom error messages created with [SetCustomErrorMessage](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.md). Without
this information, the job debugger can only give general error messages that might not clearly identify the source of the error.  
  
This variant uses the name of the provided type `T` as the handle's owner type name.
