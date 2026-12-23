---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerScript-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerScript-ctor.html"
source_sha256: 03da43d4972edc87c6231f734a64e881d6d2849b39376164167a00d5bc361d7a
---

# DownloadHandlerScript Constructor

## Declaration

```csharp
public DownloadHandlerScript();
```

### Description

Create a DownloadHandlerScript which allocates new buffers when passing data to callbacks.

This default constructor places this DownloadHanderScript into *non-preallocated mode*. This affects the operation of the ReceiveData callback.  
  
When in non-preallocated mode, a new managed byte array will be allocated each time ReceiveData is called, and the length of the array passed to ReceiveData will always be equal to the number of new bytes available for consumption.  
  
This is convenient, but may cause undesirable garbage collection. If your use case requires an implementation which avoids unnecessary garbage collection, use preallocated mode instead.

---

## Declaration

```csharp
public DownloadHandlerScript(byte[] preallocatedBuffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| preallocatedBuffer | A byte buffer into which data will be copied, for use by [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md). |

### Description

Create a DownloadHandlerScript which reuses a preallocated buffer to pass data to callbacks.

This constructor places this [DownloadHandlerScript](Networking.DownloadHandlerScript.md) into *preallocated mode*. This affects the operation of the [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md) callback.  
  
When in preallocated mode, the `preallocatedBuffer` byte array will be repeatedly reused to pass data to the [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md) callback, instead of allocating new buffers each time. The system will not zero-out the array between uses, so the `dataLength` argument to [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md) must be used to discover which bytes are new.  
  
When in this mode, the [DownloadHandlerScript](Networking.DownloadHandlerScript.md) will not allocate any memory during the download or processing of HTTP response data. If your use case is sensitive to garbage collection, usage of preallocated mode is recommended.
