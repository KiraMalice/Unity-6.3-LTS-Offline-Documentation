---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.IMultipartFormSection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.IMultipartFormSection.html"
source_sha256: fa7ba50036d8a80ebbc1d47c40b4f34bbe0ee3ca3174ffad69373b41083b2c03
---

# IMultipartFormSection

interface in
UnityEngine.Networking

## Declaration

```csharp

```

### Description

An interface for composition of data into multipart forms.

In order to provide a finer level of control for those wishing to generate multipart form data, but without forcing most users to refer to [RFC 2388](http://tools.ietf.org/html/rfc2388), Unity provides this simple interface which the UnityWebRequest API can use to serialize complex data into properly-formatted bytes.  
  
For convenience, the two general types of form sections have been encapsulated into two stock implementations of IMultipartFormSection. Both stock implementations are simply controlled via their constructors.  
  
IMultipartFormSection implementors are converted into bytes via [UnityWebRequest.SerializeFormSections](Networking.UnityWebRequest.SerializeFormSections.md).  
  
Additional resources: [MultipartFormDataSection](Networking.MultipartFormDataSection.md), [MultipartFormFileSection](Networking.MultipartFormFileSection.md).

### Properties

| Property | Description |
| --- | --- |
| [contentType](Networking.IMultipartFormSection-contentType.md) | Returns the value to use in the Content-Type header for this form section. |
| [fileName](Networking.IMultipartFormSection-fileName.md) | Returns a string denoting the desired filename of this section on the destination server. |
| [sectionData](Networking.IMultipartFormSection-sectionData.md) | Returns the raw binary data contained in this section. Must not return null or a zero-length array. |
| [sectionName](Networking.IMultipartFormSection-sectionName.md) | Returns the name of this section, if any. |
