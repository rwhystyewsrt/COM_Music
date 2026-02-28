#include <Arduino.h>

#define L1 10
#define L2 11
#define R1 12
#define R2 13

bool isPlayingL = false;
bool isPlayingR = false;
unsigned long endL = 0;
unsigned long endR = 0;
char cmdBuffer[64];
int cmdIndex = 0;

void parseCommand(char* cmd) {
    int freq, dur, ch;
    if (sscanf(cmd, "PLAY %d %d %d", &freq, &dur, &ch) == 3) {
        if (ch == 0) {
            if (freq > 0) {
                tone(L1, freq);
                tone(L2, freq);
                isPlayingL = true;
                endL = millis() + (unsigned long)dur;
            }
        } else {
            if (freq > 0) {
                tone(R1, freq);
                tone(R2, freq);
                isPlayingR = true;
                endR = millis() + (unsigned long)dur;
            }
        }
    }
}

void setup() {
    Serial.begin(115200); 
    pinMode(L1, OUTPUT); pinMode(L2, OUTPUT);
    pinMode(R1, OUTPUT); pinMode(R2, OUTPUT);
}

void loop() {
    if (isPlayingL && millis() >= endL) {
        noTone(L1); noTone(L2);
        isPlayingL = false;
    }
    if (isPlayingR && millis() >= endR) {
        noTone(R1); noTone(R2);
        isPlayingR = false;
    }
    
    while (Serial.available()) {
        char c = Serial.read();
        if (c == '\n') {
            cmdBuffer[cmdIndex] = '\0';
            parseCommand(cmdBuffer);
            cmdIndex = 0;
        } else if (cmdIndex < (int)sizeof(cmdBuffer) - 1) {
            cmdBuffer[cmdIndex++] = c;
        } else {
            cmdIndex = 0;
        }
    }
}