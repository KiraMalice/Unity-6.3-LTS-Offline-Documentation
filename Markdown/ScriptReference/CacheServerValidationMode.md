---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CacheServerValidationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CacheServerValidationMode.html"
source_sha256: 9d80a9aa43e00bdd1924362049e8f92bd6a75624c9655790098c38b3b4823b42
---

# CacheServerValidationMode

enumeration

## Declaration

```csharp

```

### Description

Options for the accelerate server validation mode.

Use this enum with [EditorSettings.cacheServerValidationMode](EditorSettings-cacheServerValidationMode.md) to select the Accelerator server validation mode for the project.
Used in conjunction with the Accelerator server [Accelerator server](../Manual/UnityAccelerator.md) settings ProtobufBlobHashRequired ProtobufBlobHashValidateGets and ProtobufBlobHashValidatePuts.

### Properties

| Property | Description |
| --- | --- |
| [Disabled](CacheServerValidationMode.Disabled.md) | Disable validation for the cache server. |
| [UploadOnly](CacheServerValidationMode.UploadOnly.md) | Calculate content hashes for uploaded artifacts and send them to the Accelerator for validation. |
| [Enabled](CacheServerValidationMode.Enabled.md) | Calculate and upload hashes. Validate Accelerator-provided hashes during downloads. |
| [Required](CacheServerValidationMode.Required.md) | Calculate and uploaded content hashes to the Accelerator. Require Accelerator-provided hashes for download validation. |
