(function (global) {
  'use strict';

  var STORAGE_KEY = 'lang';
  var FALLBACK_LANG = 'en-US';
  var LOCALES = global.I18N_LOCALES || {};
  var LANGUAGE_NAMES = {
    'zh-CN': '简体中文',
    'zh-TW': '繁體中文',
    'en-US': 'English',
    'ja-JP': '日本語',
    'ko-KR': '한국어',
    'es-ES': 'Español',
    'fr-FR': 'Français',
    'de-DE': 'Deutsch',
    'ru-RU': 'Русский'
  };
  var ZH_TW_TAGS = ['zh-tw', 'zh-hk', 'zh-mo', 'zh-hant'];
  var AUTO_LANG = 'auto';
  var onChangeCallback = null;
  var currentLang = null;
  var listenerAttached = false;

  function available() {
    return Object.keys(LOCALES);
  }

  function languageName(code) {
    return LANGUAGE_NAMES[code] || code;
  }

  function matchTag(tag) {
    if (!tag) return null;
    var lower = String(tag).toLowerCase();
    if (lower.indexOf('zh') === 0) {
      for (var i = 0; i < ZH_TW_TAGS.length; i++) {
        if (lower.indexOf(ZH_TW_TAGS[i]) === 0) return 'zh-TW';
      }
      return 'zh-CN';
    }
    if (available().indexOf(tag) !== -1) return tag;
    var base = lower.split('-')[0];
    var langs = available();
    for (var j = 0; j < langs.length; j++) {
      if (langs[j].toLowerCase().split('-')[0] === base) return langs[j];
    }
    return null;
  }

  function detect() {
    var langs = global.navigator.languages || [global.navigator.language || ''];
    for (var i = 0; i < langs.length; i++) {
      var matched = matchTag(langs[i]);
      if (matched && LOCALES[matched]) return matched;
    }
    return FALLBACK_LANG;
  }

  function getSetting() {
    var saved = null;
    try { saved = global.localStorage.getItem(STORAGE_KEY); } catch (e) {}
    if (saved === AUTO_LANG) return AUTO_LANG;
    return (saved && LOCALES[saved]) ? saved : AUTO_LANG;
  }

  function getLang() {
    if (currentLang) return currentLang;
    var setting = getSetting();
    currentLang = setting === AUTO_LANG ? detect() : setting;
    return currentLang;
  }

  function t(key, params) {
    var dict = LOCALES[getLang()] || {};
    var text = dict[key];
    if (text === undefined) text = (LOCALES[FALLBACK_LANG] || {})[key];
    if (text === undefined) text = key;
    if (!params) return text;
    return String(text).replace(/\{(\w+)\}/g, function (match, name) {
      return params[name] !== undefined && params[name] !== null ? String(params[name]) : match;
    });
  }

  function applyStatic(root) {
    var scope = root || global.document;
    scope.querySelectorAll('[data-i18n]').forEach(function (el) {
      el.textContent = t(el.getAttribute('data-i18n'));
    });
    scope.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
      el.setAttribute('placeholder', t(el.getAttribute('data-i18n-placeholder')));
    });
    scope.querySelectorAll('[data-i18n-title]').forEach(function (el) {
      el.setAttribute('title', t(el.getAttribute('data-i18n-title')));
    });
    var title = t('app.title');
    if (title !== 'app.title') global.document.title = title;
    global.document.documentElement.setAttribute('lang', getLang());
  }

  function setLang(lang) {
    if (lang !== AUTO_LANG && !LOCALES[lang]) return getLang();
    currentLang = null;
    try { global.localStorage.setItem(STORAGE_KEY, lang); } catch (e) {}
    applyStatic();
    if (typeof onChangeCallback === 'function') onChangeCallback(getLang());
    return getLang();
  }

  function toggle() {
    var choices = [AUTO_LANG].concat(available());
    var next = choices[(choices.indexOf(getSetting()) + 1) % choices.length];
    return setLang(next);
  }

  function onSystemLanguageChange() {
    if (getSetting() !== AUTO_LANG) return;
    currentLang = null;
    applyStatic();
    if (typeof onChangeCallback === 'function') onChangeCallback(getLang());
  }

  function init(onChange) {
    onChangeCallback = typeof onChange === 'function' ? onChange : null;
    if (!listenerAttached && global.addEventListener) {
      global.addEventListener('languagechange', onSystemLanguageChange);
      listenerAttached = true;
    }
    applyStatic();
    return getLang();
  }

  global.I18N = {
    available: available,
    detect: detect,
    getSetting: getSetting,
    getLang: getLang,
    setLang: setLang,
    toggle: toggle,
    languageName: languageName,
    t: t,
    applyStatic: applyStatic,
    init: init
  };
})(window);
