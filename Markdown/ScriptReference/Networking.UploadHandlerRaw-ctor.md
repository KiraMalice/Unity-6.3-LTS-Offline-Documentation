---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UploadHandlerRaw-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UploadHandlerRaw-ctor.html"
source_sha256: 3979c22600064ed33dc7c9b1c7c381c68e81854c8202c9aaf6d69d1cac01c513
---

# UploadHandlerRaw Constructor

## Declaration

```csharp
public UploadHandlerRaw(byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Raw data to transmit to the remote server. |

### Description

General constructor. Contents of the `input` argument are copied into a native buffer.

---

## Declaration

```csharp
public UploadHandlerRaw(NativeArray<byte> data,
bool transferOwnership);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The raw data to transmit to the remote server. |
| transferOwnership | When true, the upload handler takes ownership of the passed NativeArray. This means the upload handler will dispose of the NativeArray when the upload handler itself is disposed of. When false, NativeArray is owned by the caller and you must ensure it remains valid until the upload is complete. |

### Description

Creates an upload handler using NativeArray.

---

## Declaration

```csharp
public UploadHandlerRaw(ReadOnly<byte> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The raw data to transmit to the remote server. |

### Description

Creates an upload handler using a read-only NativeArray. The passed array is owned by the caller and you must ensure it remains valid until the upload is complete.
