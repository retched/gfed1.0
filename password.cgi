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
$pass = $cgi->param('pass1');
$pass2 = $cgi->param('pass2');

if(exists($roster{$login}) == 0){
  error("<b>$login</b> is not a valid login");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  if(length($cgi->param('pass2')) < 8){
    error("Passwords must be a minimum of 8 characters");
    exit;
  }
  $roster{$login}[$c_pass] = encrypt($pass2);
  error("The Password for <b>$roster{$login}[$c_name]</b> has been changed to <b>$pass2</b>.\n<br>You must re-login <a href=$script_path/login.cgi?$leagueid>here</a> to continue.");
  saveleague($leagueid);
}else{
  error("Invalid Password");
}

