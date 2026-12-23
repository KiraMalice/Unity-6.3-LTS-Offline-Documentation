---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.MultipartFormFileSection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.MultipartFormFileSection.html"
source_sha256: 6798775150e688a2d9995354936a0fbfe890cac165ad280cd9a0933b0f9572a8
---

# MultipartFormFileSection

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

  

Implements interfaces:[IMultipartFormSection](Networking.IMultipartFormSection.md)

## Declaration

```csharp

```

### Description

A helper object for adding file uploads to multipart forms via the [IMultipartFormSection] API.

This object is similar to the [MultipartFormDataSection](Networking.MultipartFormDataSection.md) object, but all constructors additionally accept (and require) a `fileName` parameter. If you omit the `fileName` parameter, this object provides a default filename.

### Properties

| Property | Description |
| --- | --- |
| [contentType](Networking.MultipartFormFileSection-contentType.md) | Returns the value of the section's Content-Type header. |
| [fileName](Networking.MultipartFormFileSection-fileName.md) | Returns a string denoting the desired filename of this section on the destination server. |
| [sectionData](Networking.MultipartFormFileSection-sectionData.md) | Returns the raw binary data contained in this section. Will not return null or a zero-length array. |
| [sectionName](Networking.MultipartFormFileSection-sectionName.md) | Returns the name of this section, if any. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultipartFormFileSection](Networking.MultipartFormFileSection-ctor.md) | Contains a named file section based on the raw bytes from data, with a custom Content-Type and file name. |
