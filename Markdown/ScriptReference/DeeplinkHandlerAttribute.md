---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DeeplinkHandlerAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DeeplinkHandlerAttribute.html"
source_sha256: 3c4bc4a4d11c92df22229c681c52f8a3717947abfcf7ae70fc608e78f8a2e0e0
---

# DeeplinkHandlerAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Decorates a public static method to serve as deeplink handler for application-level deeplinks forwarded by the Unity Editor.

Use the DeeplinkHandler attribute to decorate methods that serve as deeplink handlers in your Editor script namespace. The Unity Editor forwards deeplinks it receives to a decorated method when the dedicated namespace segment of the deeplink matches an assigned namespace from a DeeplinkHandler attribute. The Unity Editor forwards deeplinks matching the following format:  
  
`com.unity.editor://editor/{namespace}/*`  
  
where `{namespace}` is your user-defined namespace and `*` is any additional url segments or query parameters you want to send to the handler.  
  
For more information about deeplinking, refer to [Deeplinking support for local projects](https://docs.unity3d.com/hub/manual/DeeplinkingSupport.html) in the Unity Hub documentation.

### Properties

| Property | Description |
| --- | --- |
| [HandlerNamespace](DeeplinkHandlerAttribute.HandlerNamespace.md) | Specifies the namespace of the deeplink handler. This parameter is case-insensitive. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DeeplinkHandlerAttribute](DeeplinkHandlerAttribute-ctor.md) | Declares a method as a handler for application-level deeplinks. |
