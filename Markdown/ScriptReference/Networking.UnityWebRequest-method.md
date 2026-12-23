---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-method.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-method.html"
source_sha256: 085bf337ffdc131dd9912b86b6d3c98104d426208ecb08ca23509893f161a653
---

# [UnityWebRequest](Networking.UnityWebRequest.md).method

## Declaration

```csharp
public string method;
```

### Description

Defines the HTTP verb used by this [UnityWebRequest](Networking.UnityWebRequest.md), such as `GET` or `POST`.

This property may be set to any non-zero-length alphabetic string, and will be used verbatim. Therefore, this property can be employed to set the UnityWebRequest to transmit any custom HTTP verb required by an application.  
  
This property cannot be changed after calling [Send](Networking.UnityWebRequest.Send.md).  
  
**Note:** This method will always return strings in UPPERCASE. When setting the verb, the input value will automatically be converted to UPPERCASE.  
  
*Default value:* `GET`.
