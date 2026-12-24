package org.switchzero.mobile;

import android.app.Activity;
import android.os.Bundle;
import android.view.InputDevice;
import android.view.KeyEvent;
import android.content.Context;
import android.hardware.input.InputManager;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import org.json.JSONObject;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public class MainActivity extends Activity implements InputManager.InputDeviceListener {
    private TextView status;
    private TextView devices;
    private TextView lastInput;
    private InputManager inputManager;
    private android.content.SharedPreferences preferences;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        inputManager = (InputManager) getSystemService(Context.INPUT_SERVICE);
        preferences = getSharedPreferences("local_status", MODE_PRIVATE);
        inputManager.registerInputDeviceListener(this, null);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(24, 24, 24, 24);

        TextView title = new TextView(this);
        title.setText("SWITCH-ZERO Mobile · Simulation only");
        title.setTextSize(20);
        root.addView(title);

        status = new TextView(this);
        status.setText("상태: SIMULATION_ONLY");
        root.addView(status);

        devices = new TextView(this);
        root.addView(devices);

        lastInput = new TextView(this);
        lastInput.setText("마지막 입력: 없음");
        root.addView(lastInput);

        Button save = new Button(this);
        save.setText("현재 상태 저장");
        save.setOnClickListener(v -> saveStatus());
        root.addView(save);

        Button viewSaved = new Button(this);
        viewSaved.setText("저장된 상태 보기");
        viewSaved.setOnClickListener(v -> showSavedStatus());
        root.addView(viewSaved);

        TextView note = new TextView(this);
        note.setText("상태는 이 휴대폰 안에만 저장됩니다. PC 연결, Switch 명령, 인증 우회, 펌웨어 쓰기 기능은 없습니다.");
        root.addView(note);

        ScrollView scroll = new ScrollView(this);
        scroll.addView(root);
        setContentView(scroll);
        refreshDevices();
        showSavedStatus();
    }

    private JSONObject buildStatus() throws Exception {
        JSONObject json = new JSONObject();
        String controller = devices.getText().toString();
        json.put("app", "SWITCH-ZERO-Mobile");
        json.put("mode", "simulation_only");
        json.put("controller_connected", !controller.contains("아직 없습니다."));
        json.put("controller_name", controller);
        json.put("last_input", lastInput.getText().toString());
        json.put("console_access", false);
        json.put("saved_at", new SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.getDefault()).format(new Date()));
        return json;
    }

    private void saveStatus() {
        try {
            JSONObject json = buildStatus();
            preferences.edit().putString("last_status", json.toString()).apply();
            status.setText("상태: 휴대폰에 저장 완료");
        } catch (Exception e) {
            status.setText("저장 실패: " + e.getClass().getSimpleName());
        }
    }

    private void showSavedStatus() {
        String saved = preferences.getString("last_status", null);
        if (saved == null) {
            status.setText("상태: SIMULATION_ONLY · 아직 저장된 기록 없음");
            return;
        }
        try {
            JSONObject json = new JSONObject(saved);
            status.setText("상태: 저장된 시뮬레이션 기록 있음\n저장 시각: " + json.optString("saved_at", "알 수 없음")
                    + "\n마지막 기록: " + json.optString("last_input", "없음"));
        } catch (Exception e) {
            status.setText("저장된 기록을 읽을 수 없습니다.");
        }
    }

    private void refreshDevices() {
        StringBuilder b = new StringBuilder("인식된 입력 장치:\n");
        boolean found = false;
        for (int id : inputManager.getInputDeviceIds()) {
            InputDevice d = inputManager.getInputDevice(id);
            if (d != null) {
                found = true;
                b.append("• ").append(d.getName())
                 .append(" (gamepad=").append(d.supportsSource(InputDevice.SOURCE_GAMEPAD))
                 .append(", joystick=").append(d.supportsSource(InputDevice.SOURCE_JOYSTICK))
                 .append(")\n");
            }
        }
        if (!found) b.append("외부 입력 장치가 아직 없습니다.");
        devices.setText(b.toString());
    }

    @Override public boolean dispatchKeyEvent(KeyEvent event) {
        if (event.getAction() == KeyEvent.ACTION_DOWN) {
            InputDevice d = event.getDevice();
            String name = d == null ? "unknown" : d.getName();
            lastInput.setText("마지막 입력: " + KeyEvent.keyCodeToString(event.getKeyCode()) + " / " + name);
        }
        return super.dispatchKeyEvent(event);
    }

    @Override public void onInputDeviceAdded(int id) { refreshDevices(); }
    @Override public void onInputDeviceRemoved(int id) { refreshDevices(); }
    @Override public void onInputDeviceChanged(int id) { refreshDevices(); }

    @Override protected void onDestroy() {
        super.onDestroy();
        inputManager.unregisterInputDeviceListener(this);
    }
}
