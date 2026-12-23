---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.SerializeSimpleForm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.SerializeSimpleForm.html"
source_sha256: b01b0047299c219038f35be4147d4f310cb2207726dc978bb735cf4a5ac1889e
---

# [UnityWebRequest](Networking.UnityWebRequest.md).SerializeSimpleForm

## Declaration

```csharp
public static byte[] SerializeSimpleForm(Dictionary<string,string> formFields);
```

### Parameters

| Parameter | Description |
| --- | --- |
| formFields | A dictionary containing the form keys and values to serialize. |

### Returns

**byte[]**
A byte array containing the serialized form. The form's keys and values have been URL-encoded.

### Description

Serialize a dictionary of strings into a byte array containing URL-encoded UTF8 characters.

This method will URL-encode the strings, then concatenate them as if they were in an HTTP query string. Keys and values will be separated with an equals sign (=) and different key-value pairs will be separated with ampersands (&).
