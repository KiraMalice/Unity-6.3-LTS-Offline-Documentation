---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/writing-shader-set-zwrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/writing-shader-set-zwrite.html"
source_sha256: 13dc639a2853d894ded489a769f975e7c35f59bd5ad70c1953cf345030f09ab1
---

# Disable writing to the depth buffer in a shader

`ZWrite` sets whether the depth buffer contents are updated during rendering. Normally, ZWrite is enabled for opaque objects and disabled for semi-transparent ones.

Disabling ZWrite can lead to incorrect depth ordering. In this case, you need to sort geometry on the CPU.

## Examples

This example code demonstrates the syntax for using this command in a Pass block.

```
Shader "Examples/CommandExample"
{
    SubShader
    {
         // The rest of the code that defines the SubShader goes here.

        Pass
        {    
              // Disables writing to the depth buffer for this Pass
              ZWrite Off
            
              // The rest of the code that defines the Pass goes here.
        }
    }
}
```

This example code demonstrates the syntax for using this command in a SubShader block.

```
Shader "Examples/CommandExample"
{
    SubShader
    {
         // Disables writing to the depth buffer for this SubShader
         ZWrite Off

         // The rest of the code that defines the SubShader goes here.        

        Pass
        {    
              // The rest of the code that defines the Pass goes here.
        }
    }
}
```

## Additional Resources

- [ZWrite command in ShaderLab reference](SL-ZWrite.md)
