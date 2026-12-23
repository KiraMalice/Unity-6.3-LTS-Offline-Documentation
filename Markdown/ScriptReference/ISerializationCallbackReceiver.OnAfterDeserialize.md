---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ISerializationCallbackReceiver.OnAfterDeserialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ISerializationCallbackReceiver.OnAfterDeserialize.html"
source_sha256: 42c24e4f3fddc415800ec8c66f2309398ea89b0d84b8f07a3d62ec2c3afd826c
---

# [ISerializationCallbackReceiver](ISerializationCallbackReceiver.md).OnAfterDeserialize

## Declaration

```csharp
public void OnAfterDeserialize();
```

### Description

Implement this callback to transform data back into runtime data types after an object is deserialized.

Unity invokes the `OnAfterDeserialize` callback on an object after deserializing it. In this callback, you can transform the deserialized data back into your preferred runtime data type. For example, use key and value arrays to repopulate a C# `Dictionary` object.  
  
 Refer to [Custom serialization](../Manual/script-serialization-custom-serialization.md) in the Manual for more information.
