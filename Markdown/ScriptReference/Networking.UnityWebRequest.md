---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.html"
source_sha256: 27605b7ee2929d29d518d139ce8cec8ca402c55e4a0ce45dd6edfab830d7a108
---

# UnityWebRequest

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Provides methods to communicate with web servers.

`UnityWebRequest` handles the flow of HTTP communication with web servers. To post-process downloaded data and pre-process uploaded data, use [DownloadHandler](Networking.DownloadHandler.md) and [UploadHandler](Networking.UploadHandler.md) respectively.  
  
`UnityWebRequest` includes static utility functions that return `UnityWebRequest` instances configured for common use cases. For example:

- [UnityWebRequest.Get](Networking.UnityWebRequest.Get.md)
- [UnityWebRequest.Post](Networking.UnityWebRequest.Post.md)
- [UnityWebRequest.Put](Networking.UnityWebRequest.Put.md)

To send a web request from a `UnityWebRequest` instance, call [UnityWebRequest.SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md). After the `UnityWebRequest` begins to communicate with a remote server, you can't change any of the properties in that `UnityWebRequest` instance.
HTTPS is supported and the server certificate is validated against the root certificate store available on the system the app runs on. Validation can be disabled (for example, for development server using self-signed certificate) or changed to custom handling by assigning the [UnityWebRequest.certificateHandler](Networking.UnityWebRequest-certificateHandler.md) property.  
  
Depending on the platform your application runs on, `UnityWebRequest` either sets the [User-Agent header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/User-Agent) itself or leaves it for the operating system to set. `UnityWebRequest` sets the `User-Agent` header for all platforms except iOS, Xbox platforms, and WebGL.  
  
**Note**: If the device that the application runs on uses proxy settings, `UnityWebRequest` applies the proxy settings after the application sends the request.
**Note**: `UnityWebRequest` does not support WPAD PAC configuration with multiple proxy failover chain for the platforms it is supported. In case such configuration is used, `UnityWebRequest` will use the first proxy in the chain, and will not use other failover proxy in the chain in case of a request failure.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Networking;
 
public class MyBehaviour : MonoBehaviour {
    void Start() {
        StartCoroutine(GetText());
    }
 
    IEnumerator GetText() {
        UnityWebRequest www = UnityWebRequest.Get("https://www.my-server.com");
        yield return www.SendWebRequest();
 
        if (www.result != UnityWebRequest.Result.Success) {
            Debug.Log(www.error);
        }
        else {
            // Show results as text
            Debug.Log(www.downloadHandler.text);
 
            // Or retrieve results as binary data
            byte[] results = www.downloadHandler.data;
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [kHttpVerbCREATE](Networking.UnityWebRequest-kHttpVerbCREATE.md) | The string "CREATE", commonly used as the verb for an HTTP CREATE request. |
| [kHttpVerbDELETE](Networking.UnityWebRequest-kHttpVerbDELETE.md) | The string "DELETE", commonly used as the verb for an HTTP DELETE request. |
| [kHttpVerbGET](Networking.UnityWebRequest-kHttpVerbGET.md) | The string "GET", commonly used as the verb for an HTTP GET request. |
| [kHttpVerbHEAD](Networking.UnityWebRequest-kHttpVerbHEAD.md) | The string "HEAD", commonly used as the verb for an HTTP HEAD request. |
| [kHttpVerbPOST](Networking.UnityWebRequest-kHttpVerbPOST.md) | The string "POST", commonly used as the verb for an HTTP POST request. |
| [kHttpVerbPUT](Networking.UnityWebRequest-kHttpVerbPUT.md) | The string "PUT", commonly used as the verb for an HTTP PUT request. |

### Properties

| Property | Description |
| --- | --- |
| [certificateHandler](Networking.UnityWebRequest-certificateHandler.md) | Holds a reference to a CertificateHandler object, which manages certificate validation for this UnityWebRequest. |
| [disposeCertificateHandlerOnDispose](Networking.UnityWebRequest-disposeCertificateHandlerOnDispose.md) | If true, any CertificateHandler attached to this UnityWebRequest will have CertificateHandler.Dispose called automatically when UnityWebRequest.Dispose is called. |
| [disposeDownloadHandlerOnDispose](Networking.UnityWebRequest-disposeDownloadHandlerOnDispose.md) | If true, any DownloadHandler attached to this UnityWebRequest will have DownloadHandler.Dispose called automatically when UnityWebRequest.Dispose is called. |
| [disposeUploadHandlerOnDispose](Networking.UnityWebRequest-disposeUploadHandlerOnDispose.md) | If true, any UploadHandler attached to this UnityWebRequest will have UploadHandler.Dispose called automatically when UnityWebRequest.Dispose is called. |
| [downloadedBytes](Networking.UnityWebRequest-downloadedBytes.md) | Returns the number of bytes of body data the system has downloaded from the remote server. (Read Only) |
| [downloadHandler](Networking.UnityWebRequest-downloadHandler.md) | Holds a reference to a DownloadHandler object, which manages body data received from the remote server by this UnityWebRequest. |
| [downloadProgress](Networking.UnityWebRequest-downloadProgress.md) | Returns a floating-point value between 0.0 and 1.0, indicating the progress of downloading body data from the server. (Read Only) |
| [error](Networking.UnityWebRequest-error.md) | A human-readable string describing any system errors encountered by this UnityWebRequest object while handling HTTP requests or responses. The default value is null. (Read Only) |
| [httpForcedVersion](Networking.UnityWebRequest-httpForcedVersion.md) | Force the version of HTTP used when making web requests with UnityWebRequest. |
| [isDone](Networking.UnityWebRequest-isDone.md) | Returns true after the UnityWebRequest has finished communicating with the remote server. (Read Only) |
| [isModifiable](Networking.UnityWebRequest-isModifiable.md) | Returns true while a UnityWebRequest’s configuration properties can be altered. (Read Only) |
| [method](Networking.UnityWebRequest-method.md) | Defines the HTTP verb used by this UnityWebRequest, such as GET or POST. |
| [redirectLimit](Networking.UnityWebRequest-redirectLimit.md) | Indicates the number of redirects that this UnityWebRequest follows before halting with a Redirect Limit Exceeded system error. |
| [responseCode](Networking.UnityWebRequest-responseCode.md) | The numeric HTTP response code returned by the server, such as 200, 404 or 500. (Read Only) |
| [result](Networking.UnityWebRequest-result.md) | The result of this UnityWebRequest. |
| [timeout](Networking.UnityWebRequest-timeout.md) | The number of seconds after which UnityWebRequest attempts to abort the request if no response is received. |
| [uploadedBytes](Networking.UnityWebRequest-uploadedBytes.md) | Returns the number of bytes of body data the system has uploaded to the remote server. (Read Only) |
| [uploadHandler](Networking.UnityWebRequest-uploadHandler.md) | Holds a reference to the UploadHandler object which manages body data to be uploaded to the remote server. |
| [uploadProgress](Networking.UnityWebRequest-uploadProgress.md) | Returns a floating-point value between 0.0 and 1.0, indicating the progress of uploading body data to the server. |
| [uri](Networking.UnityWebRequest-uri.md) | Defines the target URI for the UnityWebRequest to communicate with. |
| [url](Networking.UnityWebRequest-url.md) | Defines the target URL for the UnityWebRequest to communicate with. |
| [useHttpContinue](Networking.UnityWebRequest-useHttpContinue.md) | Determines whether this UnityWebRequest will include Expect: 100-Continue in its outgoing request headers. (Default: true). |

### Constructors

| Constructor | Description |
| --- | --- |
| [UnityWebRequest](Networking.UnityWebRequest-ctor.md) | Creates a UnityWebRequest with the default options and no attached DownloadHandler or UploadHandler. Default method is GET. |

### Public Methods

| Method | Description |
| --- | --- |
| [Abort](Networking.UnityWebRequest.Abort.md) | If in progress, halts the UnityWebRequest as soon as possible. |
| [Dispose](Networking.UnityWebRequest.Dispose.md) | Signals that this UnityWebRequest is no longer being used, and should clean up any resources it is using. |
| [GetRequestHeader](Networking.UnityWebRequest.GetRequestHeader.md) | Retrieves the value of a custom request header. |
| [GetResponseHeader](Networking.UnityWebRequest.GetResponseHeader.md) | Retrieves the value of a response header from the latest HTTP response received. |
| [GetResponseHeaders](Networking.UnityWebRequest.GetResponseHeaders.md) | Retrieves a dictionary containing all the response headers received by this UnityWebRequest in the latest HTTP response. |
| [SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md) | Begin communicating with the remote server. |
| [SetRequestHeader](Networking.UnityWebRequest.SetRequestHeader.md) | Set a HTTP request header to a custom value. |

### Static Methods

| Method | Description |
| --- | --- |
| [ClearCookieCache](Networking.UnityWebRequest.ClearCookieCache.md) | Clears stored cookies from the cache. |
| [Delete](Networking.UnityWebRequest.Delete.md) | Creates a UnityWebRequest configured for HTTP DELETE. |
| [EscapeURL](Networking.UnityWebRequest.EscapeURL.md) | Escapes characters in a string to ensure they are URL-friendly. |
| [GenerateBoundary](Networking.UnityWebRequest.GenerateBoundary.md) | Generate a random 40-byte array for use as a multipart form boundary. |
| [Get](Networking.UnityWebRequest.Get.md) | Create a UnityWebRequest for HTTP GET. |
| [Head](Networking.UnityWebRequest.Head.md) | Creates a UnityWebRequest configured to send a HTTP HEAD request. |
| [Post](Networking.UnityWebRequest.Post.md) | Creates a UnityWebRequest configured to send form data to a server via HTTP POST. |
| [PostWwwForm](Networking.UnityWebRequest.PostWwwForm.md) | Creates a UnityWebRequest configured to send form data to a server via HTTP POST. |
| [Put](Networking.UnityWebRequest.Put.md) | Creates a UnityWebRequest configured to upload raw data to a remote server via HTTP PUT. |
| [SerializeFormSections](Networking.UnityWebRequest.SerializeFormSections.md) | Converts a List of IMultipartFormSection objects into a byte array containing raw multipart form data. |
| [SerializeSimpleForm](Networking.UnityWebRequest.SerializeSimpleForm.md) | Serialize a dictionary of strings into a byte array containing URL-encoded UTF8 characters. |
| [UnEscapeURL](Networking.UnityWebRequest.UnEscapeURL.md) | Converts URL-friendly escape sequences back to normal text. |
