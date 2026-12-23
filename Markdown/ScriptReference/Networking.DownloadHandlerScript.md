---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerScript.html"
source_sha256: 717ef07a0f742f33813e5ab49eb09b5f16add37114025dea86c0f13501e59dc0
---

# DownloadHandlerScript

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

An abstract base class for custom, scriptable [DownloadHandler](Networking.DownloadHandler.md) implementations.

Derive from `DownloadHandlerScript` and override some or all of its callbacks to implement custom data handling for key events in the download process.  
  
For example, override [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md) to implement custom handling when data arrives from the remote server and override [DownloadHandler.ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md) to implement custom handling when a Content-Length header is received.  
  
The `UnityWebRequest` system permits the pre-allocation of a managed-code byte array, which is used to deliver downloaded data to the [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md) callback. Using this function eliminates managed-code memory allocation when using classes derived from `DownloadHandlerScript`-to capture downloaded data.  
  
To make a `DownloadHandlerScript` operate with a pre-allocated managed buffer, supply a byte array to the [ctor](Networking.DownloadHandlerScript-ctor.md). The size of the byte array limits the amount of data that can be received in each `ReceiveData` call. If data arrives slowly, over many frames, the supplied byte array might be too small.  
  
**Note**: The actual downloads occur on a worker thread, but all `DownloadHandlerScript` callbacks operate on the main thread. Avoid performing computationally heavy operations from these callbacks.  
  
Additional resources: [DownloadHandler.ReceiveData](Networking.DownloadHandler.ReceiveData.md), [DownloadHandler.ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md), [DownloadHandler.CompleteContent](Networking.DownloadHandler.CompleteContent.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;

public class LoggingDownloadHandler : DownloadHandlerScript {

    // Standard scripted download handler - allocates memory on each ReceiveData callback

    public LoggingDownloadHandler(): base() {
    }

    // Pre-allocated scripted download handler
    // reuses the supplied byte array to deliver data.
    // Eliminates memory allocation.

    public LoggingDownloadHandler(byte[] buffer): base(buffer) {
    }

    // Required by DownloadHandler base class. Called when you address the 'bytes' property.

    protected override byte[] GetData() { return null; }

    // Called once per frame when data has been received from the network.

    protected override bool ReceiveData(byte[] data, int dataLength) {
        if(data == null) {
            Debug.Log("LoggingDownloadHandler :: ReceiveData - received a null/empty buffer");
            return false;
        }

        Debug.Log(string.Format("LoggingDownloadHandler :: ReceiveData - received {0} bytes", dataLength));
        return true;
    }

    // Called when all data has been received from the server and delivered via ReceiveData.

    protected override void CompleteContent() {
        Debug.Log("LoggingDownloadHandler :: CompleteContent - DOWNLOAD COMPLETE!");
    }

    // Called when a Content-Length header is received from the server.

    protected override void ReceiveContentLengthHeader(ulong contentLength) {
        Debug.Log(string.Format("LoggingDownloadHandler :: ReceiveContentLength - length {0}", contentLength));
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [DownloadHandlerScript](Networking.DownloadHandlerScript-ctor.md) | Create a DownloadHandlerScript which allocates new buffers when passing data to callbacks. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [data](Networking.DownloadHandler-data.md) | Returns the raw bytes downloaded from the remote server, or null. (Read Only) |
| [error](Networking.DownloadHandler-error.md) | Error message describing a failure that occurred inside the download handler. |
| [isDone](Networking.DownloadHandler-isDone.md) | Returns true if this DownloadHandler has been informed by its parent UnityWebRequest that all data has been received, and this DownloadHandler has completed any necessary post-download processing. (Read Only) |
| [nativeData](Networking.DownloadHandler-nativeData.md) | Provides direct access to downloaded data. |
| [text](Networking.DownloadHandler-text.md) | Convenience property. Returns the bytes from data interpreted as a UTF8 string. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.DownloadHandler.Dispose.md) | Signals that this DownloadHandler is no longer being used, and should clean up any resources it is using. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CompleteContent](Networking.DownloadHandler.CompleteContent.md) | Callback, invoked when all data has been received from the remote server. |
| [GetData](Networking.DownloadHandler.GetData.md) | Callback, invoked when the data property is accessed. |
| [GetNativeData](Networking.DownloadHandler.GetNativeData.md) | Provides allocation-free access to the downloaded data as a NativeArray. |
| [GetProgress](Networking.DownloadHandler.GetProgress.md) | Callback, invoked when UnityWebRequest.downloadProgress is accessed. |
| [GetText](Networking.DownloadHandler.GetText.md) | Callback, invoked when the text property is accessed. |
| [ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md) | Callback, invoked with a Content-Length header is received. |
| [ReceiveData](Networking.DownloadHandler.ReceiveData.md) | Callback, invoked as data is received from the remote server. |
