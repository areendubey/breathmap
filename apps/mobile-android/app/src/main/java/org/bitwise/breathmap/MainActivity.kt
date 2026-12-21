package org.bitwise.breathmap

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                Surface(modifier = Modifier.fillMaxSize()) {
                    Column(modifier = Modifier.padding(24.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        Text("BreathMap", style = MaterialTheme.typography.headlineLarge)
                        Text("Offline-capable respiratory sound screening support")
                        Text("Prototype shell — recording, quality checks and on-device inference are not connected yet.")
                        Text("For trained personnel. Experimental acoustic-pattern outputs only; not a diagnosis.")
                    }
                }
            }
        }
    }
}
