// Ví dụ: Đặt lịch khám (Android, phone, healthcare, preset minimal).
// Entity: plt.android-material3, cmp.top-app-bar, cmp.date-picker, cmp.segmented-control, cmp.list,
//         ptn.form-validation, ptn.error-state, ind.healthcare, a11y.target-size (48dp)
// Token: tokens/UidTokens.kt (uid tokens export --to compose --preset minimal)
// CHƯA build bằng Gradle trong repo này — viết theo Compose Material 3 (BOM 2024+); xem README.md mục "Chưa kiểm".
package dev.uid.examples.clinic

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.*
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import dev.uid.tokens.*
import java.time.LocalDate
import java.time.format.DateTimeFormatter
import java.util.Locale

private val vi = Locale("vi", "VN")
private val dateFmt = DateTimeFormatter.ofPattern("EEEE, dd/MM/yyyy", vi)

data class Slot(val time: String, val available: Boolean)

@Composable
fun ClinicTheme(content: @Composable () -> Unit) {
    // Material 3 color scheme từ token; giữ màu động (dynamic color) là tuỳ chọn của app thật
    MaterialTheme(colorScheme = if (isSystemInDarkTheme()) UidDarkColors else UidLightColors, content = content)
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BookingScreen(onBack: () -> Unit, onConfirm: (LocalDate, String, String) -> Unit) {
    val c = if (isSystemInDarkTheme()) UidColor.Dark else UidColor.Light
    var date by rememberSaveable { mutableStateOf(LocalDate.now().plusDays(1).toString()) }
    var showPicker by remember { mutableStateOf(false) }
    var mode by rememberSaveable { mutableIntStateOf(0) }            // 0 = tại phòng khám, 1 = khám online
    var slot by rememberSaveable { mutableStateOf<String?>(null) }
    var submitted by remember { mutableStateOf(false) }
    val slots = remember(date) {
        listOf("08:00", "08:30", "09:00", "09:30", "10:00", "14:00", "14:30", "15:00", "15:30").mapIndexed { i, t -> Slot(t, i % 4 != 2) }
    }
    val slotError = submitted && slot == null

    Scaffold(
        topBar = {
            // plt.android-material3: top app bar + nút back; Back hệ thống vẫn hoạt động
            TopAppBar(
                title = { Text("Đặt lịch khám") },
                navigationIcon = {
                    IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Quay lại") }
                },
            )
        },
        bottomBar = {
            Surface(tonalElevation = 3.dp) {
                Button(
                    onClick = {
                        submitted = true
                        slot?.let { onConfirm(LocalDate.parse(date), it, if (mode == 0) "clinic" else "online") }
                    },
                    modifier = Modifier.fillMaxWidth().padding(UidSpace.s4).heightIn(min = 48.dp),
                ) { Text("Xác nhận lịch khám") }
            }
        },
    ) { pad ->
        Column(
            Modifier.padding(pad).padding(horizontal = UidSpace.s4).fillMaxSize(),
            verticalArrangement = Arrangement.spacedBy(UidSpace.s6),
        ) {
            // Bác sĩ — trust signal ngành y: chuyên khoa, nơi công tác, chứng chỉ
            ListItem(
                headlineContent = { Text("BS. Trần Thị Mai", fontWeight = FontWeight.SemiBold) },
                supportingContent = { Text("Nhi khoa · 12 năm kinh nghiệm · Phòng khám Ánh Dương") },
                overlineContent = { Text("Bác sĩ đã chọn") },
            )

            // cmp.segmented-control
            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                listOf("Tại phòng khám", "Khám online").forEachIndexed { i, label ->
                    SegmentedButton(selected = mode == i, onClick = { mode = i }, shape = SegmentedButtonDefaults.itemShape(i, 2)) { Text(label) }
                }
            }

            // cmp.date-picker
            Column(verticalArrangement = Arrangement.spacedBy(UidSpace.s2)) {
                Text("Ngày khám", style = MaterialTheme.typography.titleSmall)
                OutlinedButton(onClick = { showPicker = true }, modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp)) {
                    Text(LocalDate.parse(date).format(dateFmt).replaceFirstChar { it.titlecase(vi) })
                }
            }

            // Khung giờ — selectableGroup cho TalkBack; ô hết chỗ có chữ, không chỉ mờ màu
            Column(verticalArrangement = Arrangement.spacedBy(UidSpace.s2)) {
                Text("Khung giờ", style = MaterialTheme.typography.titleSmall)
                LazyVerticalGrid(
                    columns = GridCells.Adaptive(minSize = 96.dp),
                    horizontalArrangement = Arrangement.spacedBy(UidSpace.s2),
                    verticalArrangement = Arrangement.spacedBy(UidSpace.s2),
                    modifier = Modifier.selectableGroup().heightIn(max = 240.dp),
                ) {
                    items(slots) { s ->
                        val selected = slot == s.time
                        FilterChip(
                            selected = selected,
                            enabled = s.available,
                            onClick = { slot = s.time },
                            label = { Text(if (s.available) s.time else "${s.time} · hết") },
                            modifier = Modifier.heightIn(min = 48.dp).semantics {
                                stateDescription = when { !s.available -> "Đã kín"; selected -> "Đã chọn"; else -> "Còn trống" }
                            },
                        )
                    }
                }
                // ptn.form-validation: lỗi nằm cạnh field, được đọc bởi TalkBack, không dùng toast
                if (slotError) {
                    Text(
                        "Vui lòng chọn một khung giờ còn trống",
                        color = c.statusDangerText,
                        style = MaterialTheme.typography.bodySmall,
                        modifier = Modifier.semantics { liveRegion = LiveRegionMode.Polite },
                    )
                }
            }

            Text(
                "Bạn có thể đổi hoặc huỷ lịch miễn phí trước giờ khám 2 tiếng.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
    }

    if (showPicker) {
        val state = rememberDatePickerState()
        DatePickerDialog(
            onDismissRequest = { showPicker = false },
            confirmButton = {
                TextButton(onClick = {
                    state.selectedDateMillis?.let {
                        date = java.time.Instant.ofEpochMilli(it).atZone(java.time.ZoneOffset.UTC).toLocalDate().toString()
                        slot = null
                    }
                    showPicker = false
                }) { Text("Chọn") }
            },
            dismissButton = { TextButton(onClick = { showPicker = false }) { Text("Huỷ") } },
        ) { DatePicker(state) }
    }
}
