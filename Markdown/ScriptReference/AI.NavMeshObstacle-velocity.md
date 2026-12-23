---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-velocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-velocity.html"
source_sha256: 1f47372a3b162fbd542a86406f191913ac25dfc1aeb7d204bf5ec88a6d28c6b4
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).velocity

## Declaration

```csharp
public Vector3 velocity;
```

### Description

Velocity at which the obstacle moves around the NavMesh.

```csharp
                        // Name this file (ManualObstacleVelocityUpdater.cs) to match the class name.
                        using System;
                        using UnityEngine;
                        using UnityEngine.AI;

                        /// <summary>
                        /// Update the current GameObject's NavMesh Obstacle velocity according to its position changes.
                        /// Useful when the position of an object is controlled by script.
                        /// </summary>
                        public class ManualObstacleVelocityUpdater : MonoBehaviour
                        {
                            NavMeshObstacle m_Obstacle;
                            Vector3 m_LastPosition;

                            void Start()
                            { 
                                m_Obstacle = GetComponent<NavMeshObstacle>(); 
                                m_LastPosition = transform.position; 
                            }

                            void Update()
                            {
                                var deltaTime = Time.deltaTime;
                                if (m_Obstacle && deltaTime > Mathf.Epsilon)
                                { 
                                    // Compute this frame's velocity 
                                    var newPosition = transform.position; 
                                    var velocity = (newPosition - m_LastPosition) / deltaTime; 
                                    m_Obstacle.velocity = velocity; 
                                    
                                    // Keep track of the last considered position 
                                    m_LastPosition = newPosition; 
                                }
                            }
                        }
```
