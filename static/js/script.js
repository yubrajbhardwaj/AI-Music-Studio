const slider = document.getElementById("pitch");
const value = document.getElementById("pitchValue");

if (slider) {
    value.textContent = slider.value;

    slider.oninput = function () {
        value.textContent = this.value;
    };
}