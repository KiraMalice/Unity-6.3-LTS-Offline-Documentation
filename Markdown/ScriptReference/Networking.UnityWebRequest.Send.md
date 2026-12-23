---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Send.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Send.html"
source_sha256: 7128c8eac1f81ccd48e228ba72a828e469660613934e869fb56fd9b3671f7885
---

**Method group is Obsolete**

# [UnityWebRequest](Networking.UnityWebRequest.md).Send

## Declaration

```csharp
Obsolete 


public AsyncOperation Send();
```

### Returns

**AsyncOperation**
An [AsyncOperation](AsyncOperation.md) indicating the progress/completion state of the UnityWebRequest. Yield this object to wait until the UnityWebRequest is done.

### Description

Begin communicating with the remote server.

After calling this method, the UnityWebRequest will perform DNS resolution (if necessary), transmit an HTTP request to the remote server at the target URL and process the server’s response.  
  
This method can only be called once on any given UnityWebRequest object. Once this method is called, you cannot change any of the UnityWebRequest’s properties.  
  
This method returns an [AsyncOperation](AsyncOperation.md) object. Yielding the AsyncOperation inside a coroutine will cause the coroutine to pause until the UnityWebRequest encounters a system error or finishes communicating.
