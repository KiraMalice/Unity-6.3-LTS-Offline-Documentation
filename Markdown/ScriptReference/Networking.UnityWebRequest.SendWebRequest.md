---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.SendWebRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.SendWebRequest.html"
source_sha256: 1f6a1315b16730864a4095b0608126998a923445ae9b0bac04109882bab35840
---

# [UnityWebRequest](Networking.UnityWebRequest.md).SendWebRequest

## Declaration

```csharp
public Networking.UnityWebRequestAsyncOperation SendWebRequest();
```

### Description

Begin communicating with the remote server.

After calling this method, the [UnityWebRequest](Networking.UnityWebRequest.md) will perform DNS resolution (if necessary), transmit an HTTP request to the remote server at the target URL and process the server’s response.  
  
This method can only be called once on any given [UnityWebRequest](Networking.UnityWebRequest.md) object.  
  
Once this method is called, you cannot change any of the UnityWebRequest’s properties. You cannot change [UnityWebRequest](Networking.UnityWebRequest.md) properties after [SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md) is called.  
  
This method returns a WebRequestAsyncOperation object. Yielding the WebRequestAsyncOperation inside a coroutine will cause the coroutine to pause until the [UnityWebRequest](Networking.UnityWebRequest.md) encounters a system error or finishes communicating.
