#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;


 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

$font = $cgi->param('font');
$table = $cgi->param('table');
$bgcolor = $cgi->param('bgcolor');
$link = $cgi->param('link');
$background = $cgi->param('background');

if($login eq 'admin' and encrypt($pass) eq $roster{'admin'}[$l_pass]){
  $roster{'admin'}[$l_fcolor] = $font;
  $roster{'admin'}[$l_tcolor] = $table;
  $roster{'admin'}[$l_bgcolor] = $bgcolor;
  $roster{'admin'}[$l_lcolor] = $link; 
  $roster{'admin'}[$l_background] = $background;

  saveleague($leagueid);
  printadmin();
  exit;
}else{
  error("You do not have authorization to change the colors");
}
